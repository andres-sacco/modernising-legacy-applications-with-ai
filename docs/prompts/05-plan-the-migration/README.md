# Step 05 · Plan the migration

We close the preparation of the monolith with a plan to extract the city catalogue gradually and with a way back.
**Nothing is migrated yet: the result of this step is a reviewed plan.** A person reviews between each prompt.

| Step | File | Role | Scope | Result |
|------|------|------|-------|--------|
| 1 | [1-investigate.md](1-investigate.md) | Migration architect (Strangler Fig, Branch by Abstraction) | Read only | Consumers, data, risks and open questions of extracting the catalogue |
| 2 | [2-execute.md](2-execute.md) | Architect who writes the plan | Writes only in `docs/05-plan-the-migration/` | Roadmap with flags, metrics, progress and rollback criteria, and an ADR |
| 3 | [3-validate.md](3-validate.md) | Skeptical reviewer | Read only, new conversation | Step / risk / evidence / severity / recommendation table |

## Flow

1. Run prompt 1 and review the report with the team, separating external calls (Gateway) from internal ones
   (interface).
2. Run prompt 2 with the corrected report. In this step "execute" means writing the plan in
   `docs/05-plan-the-migration/extraction-plan.md`.
3. Open a new conversation and run prompt 3, which simulates the worst case of each step.

The resulting plan is what steps 06 to 10 carry out: extract the city catalogue, split the data, connect the services,
activate the new service with feature flags and decommission the legacy path. The next step is 06 · Extract the first
microservice.
