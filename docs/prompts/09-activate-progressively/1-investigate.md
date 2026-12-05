# Prompt 1: investigate

**Role:** read only. What to measure and with which baseline values.

## Prompt

```text
Role: Act as an SRE specialised in progressive migrations.

Context: Current metrics of the monolith and of the City catalogue, the feature flag and the planned stages.

Task: Identify which metrics to compare between both paths, their baseline values and the risks of each stage.

Constraints: Read only. Each metric states where it comes from. Mark as hypothesis whatever is not measured today.

Format: Table of metrics with baseline value, source and associated risk.
```

## Tip

Attach screenshots or exports of the dashboards of both paths. Without measured baseline values, the thresholds the
AI proposes will be made up.

## Prepare the attachments

- The extraction plan from step 05 (stages and flags, in `docs/05-plan-the-migration/extraction-plan.md`).
- The metrics the monolith exposes today through Actuator (`health`, `info` and `metrics`):

```bash
B=http://localhost:8080/api/flights/actuator/metrics
curl -s $B | python3 -m json.tool > analysis-available-metrics.json
curl -s "$B/http.server.requests?tag=uri:/clusters/itineraries" > analysis-search-latency.json
curl -s "$B/http.server.requests?tag=uri:/clusters/itineraries&tag=status:500" > analysis-search-errors.json
```

Generate traffic before measuring (for example, several runs of `./scripts/smoke-test.sh`): without requests, the
`http.server.requests` metrics do not exist. Prometheus is not exposed yet.

Save the resulting table in `docs/09-activate-progressively/investigation-report.md` to review and correct it before
prompt 2.
