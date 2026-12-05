# Prompt 2: execute

**Role:** writes only in `docs/05-plan-the-migration/`. Write the extraction plan without touching code.

## Prompt

```text
Role: Act as the architect who writes the extraction plan approved by the team.

Context: The investigation report, already reviewed, the context map and the metrics available on both paths.

Task: Generate docs/05-plan-the-migration/extraction-plan.md: steps, flag for each stage, metrics, progress and rollback criteria.

Constraints: Do not touch code. Each step reversible and without downtime. Criteria with numeric thresholds. Only files in docs/05-plan-the-migration/.

Format: Numbered roadmap in Markdown, with a table of stages (flag, metrics, progress, rollback) and an ADR.
```

## Tip

In this step "execute" means writing the plan: nothing is migrated yet. Ask for numeric thresholds and an owner for
each flag.

## Before running it

- Attach the report from prompt 1 (`docs/05-plan-the-migration/investigation-report.md`), **already reviewed and
  corrected** by the team.
- Metrics available today in the monolith: `/api/flights/actuator/metrics` (for example `http.server.requests`,
  `jvm.*`, `hikaricp.*`).
- Start from a clean working tree (`git status`), so prompt 3 can compare only what this step generated.
