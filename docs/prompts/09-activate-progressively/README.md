# Step 09 · Activate the new service progressively

We migrate traffic from the local code to the microservice without breaking anything, with feature flags.
**Everything is tested in staging before touching the first real stage.** A person reviews between each prompt.

| Step | File | Role | Scope | Result |
|------|------|------|-------|--------|
| 1 | [1-investigate.md](1-investigate.md) | Progressive migration SRE | Read only | Table of metrics to compare with baseline value, source and risk |
| 2 | [2-execute.md](2-execute.md) | Monitoring and rollback engineer | One branch, one change at a time | Stages with thresholds, alerts, rollback condition and flag configuration |
| 3 | [3-validate.md](3-validate.md) | Skeptical reviewer | New conversation | Check / evidence / status / severity table and verdict: can it move to the next stage? |

## Flow

1. Run prompt 1 with measured baseline values: without them, the thresholds the AI proposes will be made up.
2. Run prompt 2 one change per commit, with the rollback condition as an executable rule, and test it in staging.
3. Open a new conversation and run prompt 3 before moving on to each stage.

The next step (10 · Decommission the legacy path) uses observability to confirm whether it is safe to switch off the
local code.
