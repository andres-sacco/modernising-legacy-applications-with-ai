# Prompt 2: execute

**Role:** one branch, one change at a time. Configures thresholds, alerts and the flag.

## Prompt

```text
Role: Act as the engineer who prepares the approved monitoring and rollback plan.

Context: The metrics table, already reviewed, the feature flag and the stages of the plan.

Task: Define the success criterion and the alerts for each stage, and configure the flag with its rollback condition.

Constraints: Numeric thresholds. The rollback is triggered without a new deployment. One change per commit.

Format: Table of stages with thresholds, alerts and rollback condition, plus the configuration changes.
```

## Tip

Ask for one change per commit and for the rollback condition expressed as an executable rule, not as text. Test it in
staging first.

## Before running it

```bash
git switch -c rollout/catalog-service
```

- Attach the metrics table from prompt 1 (`docs/09-activate-progressively/investigation-report.md`), **already
  reviewed** by the team.
- The table of stages goes in `docs/09-activate-progressively/monitoring-and-rollback-plan.md`.
- In this project, the local stack with `docker compose` plays the role of staging.
- The rollback must be possible without deploying: the flag cannot be a property that is only read when the
  application starts.
