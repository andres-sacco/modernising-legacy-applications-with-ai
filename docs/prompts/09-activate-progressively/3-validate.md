# Prompt 3: validate

**Role:** skeptical reviewer. Verifies each stage.

## Prompt

```text
Role: Act as a skeptical reviewer: your job is to find why a stage would go wrong.

Context: The plan, the alerts, the dashboards and the results of comparing both paths.

Task: Confirm that the rollback was tested, that the alerts fire before the user notices the problem and that the same window is compared.

Constraints: Evidence with screenshot, query or result. Do not change anything. Whatever cannot be verified stays "not verified".

Format: Table: check, evidence, status and severity, plus a verdict: can it move to the next stage?
```

## Tip

Run it in a new conversation and ask for concrete evidence: the screenshot of the alert that fired and the time the
rollback took in staging.

## Evidence to attach

- The screenshot or the log of the alert fired in staging.
- The measured time between triggering the rollback condition and the traffic returning to the old path.
- The metrics of both paths over **the same time window**.

Keep the evidence of each drill in `docs/09-activate-progressively/evidence/`: one folder per run, such as
`rollback-drill-<timestamp>/` or `rolling-restart-<timestamp>/`.
