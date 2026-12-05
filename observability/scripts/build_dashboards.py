"""Generates grafana/dashboards/catalog-rollout.json, the dashboard of the rollout of the catalog service (step 09).

Taken from scripts/build_dashboards.py of twa-observability, only with the helpers that this dashboard uses. The JSON
of Grafana is long and repetitive: edit this script and regenerate with `make dashboards`.

The panels have no coordinates: the dashboard is a list of rows, each row a list of lines and each line a list of
panels with their width and height. `layout()` calculates x and y.

Order: from what the user of the search sees to the cause.
  1. Status now          flag, rollbacks, guard, B and the alerts
  2. Same window         the local and the remote path of the catalog over the same 5 minutes
  3. Search              p95 against B, 503 and traffic
  4. Batch, cache and instances  criteria of 1a/1b and the flag of each instance
  5. Catalog service     the other side of the remote path
  6. Runtime             (collapsed) Jetty and the pools of the monolith
"""

import json
from pathlib import Path

DS = {"type": "prometheus", "uid": "prometheus"}

MONO = 'service="twa-flights-monolith"'
CAT = 'service="twa-flights-catalog"'
RUNBOOK = ("https://github.com/andres-sacco/modernising-legacy-applications-with-ai/blob/final/"
           "observability/runbooks/catalog-rollout.md")
SEARCH_URI = 'uri="/clusters/itineraries"'


def target(expr, legend="", ref="A", instant=False):
    return {"datasource": DS, "expr": expr, "legendFormat": legend, "refId": ref, "instant": instant,
            "range": not instant}


def panel(kind, title, w, h, targets, unit="short", description="", **extra):
    p = {
        "type": kind,
        "title": title,
        "description": description,
        "datasource": DS,
        "gridPos": {"x": 0, "y": 0, "w": w, "h": h},
        "targets": [target(*t) if isinstance(t, tuple) else t for t in targets],
        "fieldConfig": {"defaults": {"unit": unit}, "overrides": []},
        "options": {},
    }
    if kind == "timeseries":
        p["fieldConfig"]["defaults"]["custom"] = {"lineWidth": 1, "fillOpacity": 10, "showPoints": "never"}
        p["options"] = {"legend": {"displayMode": "list", "placement": "bottom"}, "tooltip": {"mode": "multi"}}
    for k, v in extra.items():
        if k == "thresholds":
            p["fieldConfig"]["defaults"]["thresholds"] = {"mode": "absolute", "steps": v}
            if kind == "timeseries":
                p["fieldConfig"]["defaults"]["custom"]["thresholdsStyle"] = {"mode": "line+area"}
            else:
                p["fieldConfig"]["defaults"]["color"] = {"mode": "thresholds"}
        elif k == "min_max":
            p["fieldConfig"]["defaults"]["min"], p["fieldConfig"]["defaults"]["max"] = v
        elif k == "overrides":
            p["fieldConfig"]["overrides"] = v
        else:
            p[k] = v
    return p


def stat(title, w, h, expr, unit="short", description="", thresholds=None, legend=""):
    options = {"reduceOptions": {"calcs": ["lastNotNull"]}, "graphMode": "none", "colorMode": "background"}
    p = panel("stat", title, w, h, [(expr, legend, "A", True)], unit=unit, description=description, options=options)
    if thresholds:
        p["fieldConfig"]["defaults"]["thresholds"] = {"mode": "absolute", "steps": thresholds}
        p["fieldConfig"]["defaults"]["color"] = {"mode": "thresholds"}
    return p


def alert_list(title, w, h):
    return {"type": "alertlist", "title": title, "gridPos": {"x": 0, "y": 0, "w": w, "h": h},
            "description": "Active alerts of Alertmanager. Each one has its runbook in observability/runbooks/.",
            "options": {"alertInstanceLabelFilter": "", "datasource": "Alertmanager", "groupMode": "default",
                        "maxItems": 20, "showInstances": True, "sortOrder": 1,
                        "stateFilter": {"firing": True, "pending": True, "normal": False}, "viewMode": "list"}}


def layout(sections):
    """Assigns id and gridPos. sections: [(title of the row or None, collapsed, [line, ...])]; line: [panel, ...]."""
    out, y, next_id = [], 0, 1
    for title, collapsed, lines in sections:
        row = None
        if title is not None:
            row = {"id": next_id, "type": "row", "title": title, "collapsed": collapsed,
                   "gridPos": {"x": 0, "y": y, "w": 24, "h": 1}, "panels": []}
            next_id += 1
            out.append(row)
            y += 1
        for line in lines:
            x, height = 0, 0
            for p in line:
                p["id"] = next_id
                next_id += 1
                p["gridPos"].update({"x": x, "y": y})
                x += p["gridPos"]["w"]
                height = max(height, p["gridPos"]["h"])
                (row["panels"] if collapsed else out).append(p)
            assert x <= 24, f"The line of '{line[0]['title']}' is {x} columns wide"
            y += height
        if collapsed:
            y = row["gridPos"]["y"] + 1
    return out


# Local in blue and remote in orange in every panel of the comparison
PATH_COLORS = [
    {"matcher": {"id": "byRegexp", "options": ".*local.*"},
     "properties": [{"id": "color", "value": {"mode": "fixed", "fixedColor": "blue"}}]},
    {"matcher": {"id": "byRegexp", "options": ".*remote.*"},
     "properties": [{"id": "color", "value": {"mode": "fixed", "fixedColor": "orange"}}]},
]
FLAG_AXIS = [{"matcher": {"id": "byRegexp", "options": "flag.*"},
              "properties": [{"id": "custom.axisPlacement", "value": "right"}, {"id": "unit", "value": "percent"},
                             {"id": "min", "value": 0}, {"id": "max", "value": 100},
                             {"id": "custom.lineStyle", "value": {"fill": "dash", "dash": [10, 10]}},
                             {"id": "color", "value": {"mode": "fixed", "fixedColor": "purple"}}]}]
FLAG = ("catalog:rollout_remote_percentage:max", "flag % remote", "Z")

status_now = [
    [
        stat("Flag (% remote)", 4, 4, "catalog:rollout_remote_percentage:max", unit="percent",
             description="catalog_rollout_remote_percentage: the percentage each instance applies (the maximum).",
             thresholds=[{"color": "blue", "value": None}, {"color": "orange", "value": 1}]),
        stat("Guard rollbacks (24 h)", 4, 4,
             f"sum(increase(catalog_rollout_rollbacks_total{{{MONO}}}[24h])) or vector(0)",
             description="catalog_rollout_rollbacks_total. Above 0, do not raise the percentage again without "
                         "reviewing the cause (CatalogRolloutRolledBack).",
             thresholds=[{"color": "green", "value": None}, {"color": "red", "value": 1}]),
        stat("Remote calls / min-calls", 4, 4,
             f"min(sum by (instance) (increase(catalog_lookup_seconds_count{{{MONO}, path=\"remote\"}}[2m])) "
             f"* on (instance) catalog_rollout_guard_window_seconds{{{MONO}}} / 120 "
             f"/ on (instance) catalog_rollout_guard_min_calls{{{MONO}}})", unit="percentunit",
             description="Remote calls per guard window over min-calls, in the instance with the least traffic. "
                         "Below 100 % the guard does not evaluate: CatalogRolloutGuardBlind.",
             thresholds=[{"color": "red", "value": None}, {"color": "green", "value": 1}]),
        stat("Baseline B (search p95)", 4, 4, "search:latency_seconds:p95_baseline7d", unit="s",
             description="Median of the 5 min p95 values of the last 7 days with the flag at 0 %. No value: "
                         "CatalogSearchLatency cannot fire."),
        stat("History of B", 4, 4, "search:latency_seconds:p95_baseline7d_hours", unit="h",
             description="Hours with the flag at 0 % that B uses. The plan asks for 168 (7 days).",
             thresholds=[{"color": "orange", "value": None}, {"color": "green", "value": 168}]),
        stat("Search p95 now", 4, 4, "search:latency_seconds:p95_5m", unit="s",
             description="p95 of the searches with 200 in the last 5 minutes."),
    ],
    [alert_list("Active alerts", 24, 6)],
]

same_window = [
    [
        panel("timeseries", "Calls by path", 12, 8,
              [("catalog:lookup_calls:rate5m", "{{path}}"), FLAG], unit="reqps", overrides=PATH_COLORS + FLAG_AXIS,
              description="catalog.lookup by path, over the same 5 minute window. The dashed line is the "
                          "flag: at 5 % the remote calls must be ≈ 5 % of the total."),
        panel("timeseries", "Errors by path", 12, 8,
              [("catalog:lookup_error:ratio_rate5m", "{{path}}")], unit="percentunit", overrides=PATH_COLORS,
              thresholds=[{"color": "transparent", "value": None}, {"color": "orange", "value": 0.005},
                          {"color": "red", "value": 0.05}],
              description="result=error / total. 0.5 % sustained (A2) and 5 % in one window (A1) are the rules of the "
                          "guard, which evaluates every 10 s."),
    ],
    [
        panel("timeseries", "p95 and p99 by path", 12, 8,
              [("catalog:lookup_latency_seconds:p95_5m", "p95 {{path}}", "A"),
               ("catalog:lookup_latency_seconds:p99_5m", "p99 {{path}}", "B"),
               ('catalog:lookup_latency_seconds:p95_baseline7d{path="local"}', "p95 local B (7 d)", "C")],
              unit="s", overrides=PATH_COLORS,
              description="From the histogram buckets, over the same 5 minutes for both paths. "
                          "CatalogRemoteLatencyVsLocal: remote p95 > 3 × the local one and > 10 ms."),
        panel("timeseries", "Mean by path", 12, 8,
              [("catalog:lookup_latency_seconds:mean_5m", "{{path}}")], unit="s", overrides=PATH_COLORS,
              thresholds=[{"color": "transparent", "value": None}, {"color": "red", "value": 0.05}],
              description="The metric of A3 (remote mean > 50 ms in 6 consecutive guard windows)."),
    ],
]

search = [
    [
        panel("timeseries", "Search p95 against B", 12, 8,
              [("search:latency_seconds:p95_5m", "p95 5 min", "A"),
               ("search:latency_seconds:p95_baseline7d", "B", "B"),
               ("1.1 * search:latency_seconds:p95_baseline7d", "B + 10 % (success criterion)", "C"),
               ("1.2 * search:latency_seconds:p95_baseline7d", "B + 20 % (A4)", "D"), FLAG],
              unit="s", overrides=FLAG_AXIS,
              description="The split is per call, not per search: the search p95 cannot be separated by "
                          "path. It is compared against B, measured with the flag at 0 %."),
        panel("timeseries", "Search 503s", 12, 8,
              [("search:unavailable:ratio_rate5m", "503 / total")], unit="percentunit",
              thresholds=[{"color": "transparent", "value": None}, {"color": "orange", "value": 0.001},
                          {"color": "red", "value": 0.005}],
              description="Success criterion ≤ 0.1 %; A5 fires with > 0.5 % for 10 minutes."),
    ],
    [
        panel("timeseries", "Searches by status", 24, 7,
              [("search:requests:rate5m", "{{status}}")], unit="reqps"),
    ],
]

batch_cache = [
    [
        panel("timeseries", "Catalog lookups per search (1a)", 8, 7,
              [("catalog:lookups_per_search:rate5m", "lookups / search")],
              thresholds=[{"color": "transparent", "value": None}, {"color": "red", "value": 4}],
              description="catalog.lookup (after the cache) over the searches. Criterion of 1a: ≤ 4. Without the "
                          "batch it was ~11."),
        panel("timeseries", "Cache hit ratio (1b)", 8, 7,
              [("catalog:cache_hit:ratio_rate5m", "hit ratio")], unit="percentunit", min_max=(0, 1),
              thresholds=[{"color": "red", "value": None}, {"color": "transparent", "value": 0.95}],
              description="cache.gets of catalog-cities. Criterion of 1b: ≥ 95 % after 10 min of warm-up."),
        panel("timeseries", "Flag by instance", 8, 7,
              [(f"catalog_rollout_remote_percentage{{{MONO}}}", "{{instance}}")], unit="percent", min_max=(0, 100),
              description="What each instance applies. A rollback in one instance reaches the other through the "
                          "catalog_rollout table in ≤ 5 s."),
    ],
]

catalog_service = [
    [
        panel("timeseries", "Service requests by endpoint", 8, 8,
              [(f"sum by (uri, status) (rate(http_server_requests_seconds_count{{{CAT}}}[$__rate_interval]))",
                "{{uri}} {{status}}")], unit="reqps"),
        panel("timeseries", "Service p95 by endpoint", 8, 8,
              [(f"histogram_quantile(0.95, sum by (uri, le) (rate(http_server_requests_seconds_bucket{{{CAT}}}"
                f"[$__rate_interval])))", "{{uri}}")], unit="s",
              description="On the server side: the difference with the remote p95 of the monolith is the network and "
                          "the HTTP client."),
        panel("timeseries", "Catalog database pool", 8, 8,
              [(f"max(hikaricp_connections_active{{{CAT}}})", "active", "A"),
               (f"max(hikaricp_connections_pending{{{CAT}}})", "pending", "B"),
               (f"max(hikaricp_connections_max{{{CAT}}})", "maximum", "C")],
              description="Criterion of 4b: pending = 0. The pool has 5 connections."),
    ],
]

runtime = [
    [
        panel("timeseries", "Monolith Jetty threads", 12, 7,
              [(f"sum by (instance) (jetty_threads_busy{{{MONO}}})", "busy {{instance}}", "A"),
               (f"max(jetty_threads_config_max{{{MONO}}})", "maximum", "B")]),
        panel("timeseries", "Monolith database pool", 12, 7,
              [(f"max(hikaricp_connections_active{{{MONO}}})", "active", "A"),
               (f"max(hikaricp_connections_pending{{{MONO}}})", "pending", "B")]),
    ],
]

dashboard = {
    "uid": "catalog-rollout",
    "title": "Catalog rollout",
    "description": "Progressive activation of the catalog service (step 09): flag, guard, comparison of the two "
                   "paths over the same window and the search against baseline B.",
    "tags": ["twa", "flights", "catalog", "rollout"],
    "timezone": "browser",
    "schemaVersion": 41,
    "version": 1,
    "editable": False,
    "graphTooltip": 1,
    "refresh": "30s",
    "time": {"from": "now-3h", "to": "now"},
    "templating": {"list": []},
    "annotations": {"list": [
        {"builtIn": 1, "datasource": {"type": "grafana", "uid": "-- Grafana --"}, "enable": True, "hide": True,
         "name": "Annotations & Alerts", "type": "dashboard"},
        {"name": "Flag changes", "datasource": DS, "enable": True, "iconColor": "purple",
         "expr": "changes(catalog:rollout_remote_percentage:max[1m]) > 0", "step": "15s",
         "titleFormat": "Flag change", "textFormat": "The remote percentage changed"},
        {"name": "Guard rollbacks", "datasource": DS, "enable": True, "iconColor": "red",
         "expr": f"increase(catalog_rollout_rollbacks_total{{{MONO}}}[1m]) > 0", "step": "15s",
         "titleFormat": "Rollback {{rule}}", "textFormat": "CatalogRolloutGuard went back to 0 %"},
    ]},
    "links": [{"title": "Runbook", "type": "link", "url": RUNBOOK, "targetBlank": True}],
    "panels": layout([
        ("Status now", False, status_now),
        ("Same window: local against remote", False, same_window),
        ("Search", False, search),
        ("Batch, cache and instances", False, batch_cache),
        ("Catalog service", False, catalog_service),
        ("Runtime", True, runtime),
    ]),
}

out = Path(__file__).resolve().parent.parent / "grafana" / "dashboards" / "catalog-rollout.json"
out.write_text(json.dumps(dashboard, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out}")
