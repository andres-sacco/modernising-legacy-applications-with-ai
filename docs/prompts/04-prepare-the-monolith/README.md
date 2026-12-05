# Step 04 · Prepare the monolith

Before extracting services, we tidy up the monolith from the inside and turn it into a modular monolith. **This step
does modify code**: each step runs in isolation, on a branch, and is validated, with the safety net from step 03
(create a safety net) checking that the behaviour does not change. A person reviews between each prompt.

| Step | File | Role | Scope | Result |
|------|------|------|-------|--------|
| 1 | [1-investigate.md](1-investigate.md) | Refactoring specialist | Read only | Refactor plan in small, reversible steps, from lowest to highest risk |
| 2 | [2-execute.md](2-execute.md) | Developer who applies the plan | One branch, one step at a time | Moved classes, public interface of each module, one commit per step |
| 3 | [3-validate.md](3-validate.md) | Skeptical reviewer | Read only, new conversation | Check / evidence / status table and verdict on the merge |

## Flow

1. Run prompt 1 and review the plan: the steps must be small, ordered by risk and each with its way of verifying it.
2. Run prompt 2 **once per step** of the plan, never the whole plan. If a step fails, discard the commit and go back
   to the previous one.
3. Open a new conversation and run prompt 3 to check that the refactor did not change the behaviour.

The next step (05 · Plan the migration) plans the extraction of the city catalogue on top of this modular monolith.
