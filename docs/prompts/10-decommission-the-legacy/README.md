# Step 10 · Decommission the legacy path

We validate and close the migration with confidence. **Evidence first, deletion afterwards, and everything reversible
with git.** Here the validate role is the most skeptical: it looks for reasons NOT to switch off the old path.

| Step | File | Role | Scope | Result |
|------|------|------|-------|--------|
| 1 | [1-investigate.md](1-investigate.md) | Reliability engineer | Read only | Evidence per signal, pending consumers and open risks |
| 2 | [2-execute.md](2-execute.md) | Engineer who carries out the closing | One branch, one step at a time | Flag and local code removed, tables archived and documentation updated |
| 3 | [3-validate.md](3-validate.md) | Skeptical reviewer | New conversation, before merging | Closing checklist with status per condition, final verdict and pending items |

## Flow

1. Run prompt 1 with exports of the dashboards: whatever is not measured stays "no evidence".
2. Run prompt 2 archiving first (git tag and database backup) and deleting afterwards, one pull request per step.
3. Open a new conversation and run prompt 3 before merging: nothing is approved if evidence is missing.

This is the last step: the monolith was modernised without rewriting it from scratch, with every step controlled and
reversible.
