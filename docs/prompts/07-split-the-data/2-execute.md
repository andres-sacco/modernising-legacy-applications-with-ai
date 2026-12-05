# Prompt 2: execute

**Role:** one branch, one script per stage. Generates migrations, outbox and rollback.

## Prompt

```text
Role: Act as the developer who carries out the approved data split.

Context: The report, already reviewed, the Catalogue service and a copy of the database for testing.

Task: Generate the migration scripts per stage, the FK change to IATA code and the outbox table with its publisher.

Constraints: Reversible steps, without downtime or data loss. One script per stage, with its rollback script.

Format: Versioned scripts, one commit per stage and a summary of what was created.
```

## Tip

Ask for one script per stage with its rollback and version them with Flyway or Liquibase. Run them first on a copy of
the database, never against production.

## Before running it

```bash
git switch -c data/catalog-split

# Copy of the database to test the scripts
docker exec flights-db mysqldump -uroot -pmuppet flights > copy-flights.sql
```

- Attach the report from prompt 1 (`docs/07-split-the-data/investigation-report.md`), **already reviewed** by the
  team.
- The project already uses Flyway (`src/main/resources/db/migration`, versions `V1.x`). Each stage goes in a **new**
  migration: existing ones are not edited (the project hook blocks it).
- Flyway Community does not run rollbacks: ask for the rollback scripts as separate files (for example in
  `src/main/resources/db/rollback/`), outside the folder Flyway applies.
