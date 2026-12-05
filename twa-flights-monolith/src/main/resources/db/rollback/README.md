# Migration rollbacks

Flyway Community does not run undo migrations: each `U<version>__<description>.sql` in this folder undoes the
`V<version>__<description>.sql` in `../migration` and is run **by hand**. Flyway does not read this folder.

## Rules

1. **First on a copy** of the database (`docker exec flights-db mysqldump -uroot -pmuppet flights > copy-flights.sql`),
   never directly against production.
2. **In reverse order:** the last applied stage is undone first. Each script says what must be undone before it.
3. **First the application, then the database:** deploy the version of the monolith without the migration (or turn the
   flag off) and only then run the rollback. Each script deletes its row from `flyway_schema_history`, so the version
   with the migration applies it again if it is deployed again.

```bash
docker exec -i flights-db mysql -uroot -pmuppet flights < twa-flights-monolith/src/main/resources/db/rollback/U1.11__create_catalog_outbox.sql
```

## Stages of the catalog data split (step 07, split the data)

| Stage | Migration | Rollback | Before the rollback | Loses data? |
|-------|-----------|----------|---------------------|-------------|
| 1 | `V1.8__unique_catalog_codes` | `U1.8` | U1.9 applied | No: it drops indexes |
| 2 | `V1.9__catalog_fk_by_code_expand` | `U1.9` | U1.10 applied | No: the columns by code are a copy of the columns by id |
| 3 | `V1.10__catalog_fk_by_code_contract` | `U1.10` | U1.11 applied. The script lists the rows that would prevent recreating the FKs by id | No |
| 4 | `V1.11__create_catalog_outbox` | `U1.11` | U1.12 applied. Publisher turned off (`CATALOG_COPY_ENABLED=false`) | No: the outbox is derived from the catalog tables |
| 2 (fix) | `V1.12__catalog_code_triggers_without_binary` | `U1.12` | Nothing | No: it only changes the update triggers of V1.9, with the same logic. Run it before U1.9, because U1.9 drops the triggers by their original name |
| 5 | `twa-flights-catalog/.../db/copy/V1.0__create_catalog_copy_tables` | `twa-flights-catalog/.../db/rollback/U1.0__create_catalog_copy_tables` (on the `catalog` database) | Publisher turned off | No: the copy is rebuilt from the outbox |
| Step 08 (connect the services) | `V1.13__create_city_replica` | `U1.13` | Consumer turned off (`CATALOG_EVENTS_ENABLED=false`) | No: the replica is rebuilt from the `CiudadActualizada` events |

Stage 5 can also be reverted **without touching the database**: with `CATALOG_COPY_ENABLED=false` the service does not
open the `catalog` database or read the outbox, and its reads stay on `flights` as before.

## Progressive activation of the catalog service (step 09, activate the new service progressively)

| Stage | Migration | Rollback | Before the rollback | Loses data? |
|-------|-----------|----------|---------------------|-------------|
| Runtime flag | `V1.14__create_catalog_rollout` | `U1.14` | The version without the flag deployed (`catalog.mode` decides again) | Yes: the history of flag changes (`catalog_rollout_history`). Export it first if needed |
