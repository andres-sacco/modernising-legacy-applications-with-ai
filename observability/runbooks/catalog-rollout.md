# Runbooks · rollout of the catalog service

Alerts of `observability/prometheus/rules/catalog-rollout-alerts.rules.yml`. The stages, thresholds and rollback test
are in the monitoring and rollback plan that step 09 writes in
`docs/09-activate-progressively/monitoring-and-rollback-plan.md`.
Dashboard: http://localhost:3000/d/catalog-rollout.

**Manual rollback (any alert):**

```bash
curl -X PUT http://localhost:8080/api/flights/catalog/rollout \
  -H "X-Api-Key: twa-catalog-rollout-local-key" -H "Content-Type: application/json" \
  -d '{"remotePercentage":0,"updatedBy":"on-call","reason":"Rollback: <alert>"}'
```

If the API does not respond: `docker exec flights-db mysql -uroot -pmuppet flights -e "UPDATE catalog_rollout SET
remote_percentage=0, updated_by='on-call', reason='rollback' WHERE id=1"`. Each instance reads it in ≤ 5 s.

## CatalogRolloutRolledBack

The guard (`CatalogRolloutGuard`) has already set the flag to 0 %. The `rule` label says why:
`CatalogRemoteErrorsCritical` (> 5 % errors and at least 3 errors in a 10 s window), `CatalogRemoteErrors` (> 0.5 % in
6 consecutive windows) or `CatalogRemoteLatency` (mean > 50 ms in 6 consecutive windows).

1. Confirm that the flag stayed at 0 % in the "Flag" panel and in `catalog_rollout_history`
   (`SELECT * FROM catalog_rollout_history ORDER BY id DESC LIMIT 5`). If the database was not responding, the 0 % only
   applies to that instance: do the manual rollback.
2. Look for the cause: `docker logs twa-flights-catalog`, the "Catalog service" row and the `ALERT` line in
   `docker logs twa-flights-monolith`.
3. **Do not raise the percentage again** until you have the cause and the fix.

## CatalogSearchLatency

Search p95 > B + 20 % for 10 minutes with remote traffic (A4). The guard does not see it: it watches each call to the
catalog, not the search. Do the manual rollback and check the "p95 and p99 by path" panel: if the remote path is not
slower, the cause is something else (providers) and you can go back to the stage when it returns to normal.

## CatalogUnavailable503

> 0.5 % of the searches with 503 for 10 minutes with remote traffic (A5). The guard cuts service outages earlier
(A1/A2); if this alert arrives, the guard did not act: check `CatalogRolloutGuardBlind` and do the manual rollback.

## CatalogRemoteLatencyVsLocal

p95 of the remote path > 3 times the local one in the same window, and > 10 ms. It is the degradation that A3
(mean > 50 ms) does not see: with ~11 calls per search without the batch, 3 times more per call shows up in the search
before reaching 50 ms. Manual rollback if it persists; check the catalog pool (`hikaricp_connections_pending`) and the
server p95.

## CatalogRolloutGuardBlind

An instance has the flag above 0 % but fewer remote calls per window than `min-calls` (10 every 10 s), or does not have
the guard turned on: the guard skips all its windows and the automatic rollback is effectively off.
Options: raise the percentage (if the stage allows it), lower `CATALOG_ROLLOUT_GUARD_MIN_CALLS` (more false positives)
or go back to 0 % until there is traffic. Do not move to the next stage with this alert active.

## CatalogRolloutBaselineMissing

The flag is above 0 % and there is no baseline B (there is no history with the flag at 0 %), so
`CatalogSearchLatency` cannot fire. Go back to 0 %, let traffic run with the flag at 0 % (7 days for the baseline of
the plan) and only then raise it. `CatalogRolloutBaselineShort` (info) warns when B has less than 7 days.

## TwaMonolithDown

Prometheus cannot scrape the monolith (or does not find any instance: `TwaMonolithAbsent`). Without the monolith there
are none of the rollout metrics. `docker ps`, `docker logs twa-flights-monolith`.

## TwaCatalogServiceDown

The catalog service does not respond. With the flag above 0 % it is a page: the guard should go back to 0 % in less
than 25 s (`CatalogRolloutRolledBack`); if that does not arrive, do the manual rollback. With the flag at 0 % it is a
ticket (`TwaCatalogServiceDownNoTraffic`): the search does not use it.
