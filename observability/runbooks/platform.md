# Runbooks · observability platform

Alerts of `observability/prometheus/rules/platform.rules.yml`: they are not about a service but about the stack that
watches it.

## Watchdog

It is always firing. If the `deadman` receiver stops receiving it, Prometheus or Alertmanager are down and no other
alert will arrive.

## PrometheusRuleEvaluationFailures

Prometheus cannot evaluate a rule group: its alerts do not fire. See the error at
http://localhost:9090/rules and validate with `make check-observability`.

## PrometheusNotificationsFailing

Prometheus does not reach Alertmanager. `docker logs alertmanager` and `docker logs prometheus`.

## AlertmanagerNotificationsFailing

Alertmanager cannot notify. The most common case locally:
`observability/alertmanager/secrets/slack-webhook-url` is missing, so **no `page` or `ticket` alert reaches
anyone**. Create the file with the Slack webhook and `make reload-observability`.
