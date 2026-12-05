# Prompt 3: validate

**Role:** skeptical reviewer. Looks for reasons not to switch off.

## Prompt

```text
Role: Act as a skeptical reviewer: your job is to find reasons NOT to switch off the local code.

Context: The report, the checklist in docs/10-decommission-the-legacy/closing-checklist.md, the dashboards and the closing diff.

Task: Look for signs of regression, references to the old path that survive and seasonality not yet covered.

Constraints: Evidence with query, panel or file. Do not approve if evidence is missing. Whatever cannot be verified stays "not verified".

Format: Closing checklist with status per condition, final verdict and pending items.
```

## Tip

Run it in a new conversation. Ask it to review seasonality in particular (has a peak season already gone by?) and the
consumers that still use the old path.

```bash
git diff --stat main...HEAD
git diff main...HEAD > analysis-diff-closing.txt
```
