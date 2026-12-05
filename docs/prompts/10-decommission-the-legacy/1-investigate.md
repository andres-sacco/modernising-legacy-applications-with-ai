# Prompt 1: investigate

**Role:** read only. Gather the evidence to decide.

## Prompt

```text
Role: Act as a reliability engineer preparing the final validation of a migration.

Context: Metrics, logs and traces of both paths, the state of the flag and the code that still references the old path.

Task: Gather the evidence to decide whether the local code can be switched off: before and after comparison, edge cases and pending consumers.

Constraints: Read only. Each data point states its source and its time window. Whatever is not measured is "no evidence".

Format: Report with evidence per signal, pending consumers and open risks.
```

## Tip

Attach exports of the dashboards, not just descriptions. Ask it to mark as "no evidence" everything that is not
measured.

## Prepare the attachments

- Exports of the metrics of both paths (see step 09, activate the new service progressively), with their time window.
- The logs of the evaluated period: `docker logs twa-flights-monolith > analysis-logs.txt 2>&1`
- The code that still uses the old path, for example by searching for the classes and interfaces of the local
  catalogue module with `grep -rn` over `src/main/java`.

Save the resulting report in `docs/10-decommission-the-legacy/investigation-report.md` to review and correct it before
prompt 2.
