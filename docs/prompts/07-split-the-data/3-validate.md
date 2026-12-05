# Prompt 3: validate

**Role:** skeptical reviewer. Verifies the data.

## Prompt

```text
Role: Act as a skeptical reviewer of data migrations.

Context: The scripts, the schema before and after, and a copy of test data.

Task: Check counts and checksums, that each table has a single owner, that no cross FKs remain and that the rollback works.

Constraints: Evidence with query and result. Do not run anything in production. Whatever cannot be verified stays "not verified".

Format: Table: check, evidence and status, plus a verdict: can it be migrated?
```

## Tip

Run it in a new conversation. Ask for evidence as queries and results: counts, checksums and a test of the rollback.

```bash
# Counts and checksums, before and after each stage
docker exec flights-db mysql -uroot -pmuppet flights -e "SELECT table_name, table_rows FROM information_schema.tables WHERE table_schema='flights';"
docker exec flights-db mysql -uroot -pmuppet flights -e "CHECKSUM TABLE city, country, continent, commercial_policy, commercial_policy_carrier;"

# Remaining foreign keys
docker exec flights-db mysql -uroot -pmuppet -e "SELECT table_name, column_name, referenced_table_name FROM information_schema.key_column_usage WHERE table_schema='flights' AND referenced_table_name IS NOT NULL;"
```

`table_rows` is approximate in InnoDB: for exact counts use `SELECT COUNT(*)` per table.
