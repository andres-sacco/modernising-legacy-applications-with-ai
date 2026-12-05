# Step 03 · Create a safety net

Before moving any code, we need tests that warn us if we break something. **The tests do not touch production code:
they document what already exists.** The code is legacy on purpose: its behaviour is characterised, not fixed. A
person reviews between each prompt.

| Step | File | Role | Scope | Result |
|------|------|------|-------|--------|
| 1 | [1-investigate.md](1-investigate.md) | QA engineer | Read only | Behaviours to protect, ordered by risk, with test type and difficulty |
| 2 | [2-execute.md](2-execute.md) | Developer who writes the tests | Writes only in `src/test` | JUnit 5 characterisation tests, one commit per module |
| 3 | [3-validate.md](3-validate.md) | Skeptical reviewer | Read only, new conversation | Test / finding / evidence / severity table and verdict: does the net allow the migration? |

## Flow

1. Run prompt 1 and review the list with someone from the business: they know which flows must not fail.
2. Run prompt 2 module by module. Each test runs against the current system and must pass.
3. Open a new conversation and run prompt 3, which tries to prove that the net has holes.

With the net in place, the next step (04 · Prepare the monolith) reorganises the monolith into modules, using these
tests to check that nothing changes.
