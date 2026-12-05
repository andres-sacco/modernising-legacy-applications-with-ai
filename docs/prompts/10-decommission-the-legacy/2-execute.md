# Prompt 2: execute

**Role:** one branch, one step at a time. Removes the flag and the old code.

## Prompt

```text
Role: Act as the engineer who carries out the closing approved by the team.

Context: The report, already reviewed, the closing checklist and the repository on a new branch.

Task: Remove the feature flag and the local code, archive the old tables and update the documentation and the final architecture.

Constraints: One step per commit, reversible with git. Archive before deleting. Do not remove anything with pending consumers.

Format: Small pull requests, a summary of what was removed and the updated documentation.
```

## Tip

Archive the code and the tables first (git tag and database backup) and only then delete. One pull request per step,
so any of them can be reverted.

## Before running it

```bash
# Archive: tag the code and back up the database
git tag before-closing-local-catalog
docker exec flights-db mysqldump -uroot -pmuppet flights > backup-before-closing.sql

git switch -c cleanup/local-catalog
```

- Attach the report from prompt 1 (`docs/10-decommission-the-legacy/investigation-report.md`), **already reviewed** by
  the team, and the closing checklist (`docs/10-decommission-the-legacy/closing-checklist.md`).
- Dropping tables is a schema change: it goes in a **new** Flyway migration, never by editing an existing one.
- After each step: `mvn -B test` and `./scripts/smoke-test.sh` with the stack running (skill `verify-app`).
