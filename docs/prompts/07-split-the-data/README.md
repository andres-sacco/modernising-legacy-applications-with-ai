# Step 07 · Split the data

We move from a shared database to data per service. **Nothing ever runs against production: everything is tested
first on a copy.** A person reviews between each prompt.

| Step | File | Role | Scope | Result |
|------|------|------|-------|--------|
| 1 | [1-investigate.md](1-investigate.md) | Data architect | Read only | Owner of each table and crossings between boundaries with their alternative (API, event or read copy) |
| 2 | [2-execute.md](2-execute.md) | Developer who splits the data | One branch, one script per stage | Migrations per stage with their rollback, FK change to IATA code and outbox with its publisher |
| 3 | [3-validate.md](3-validate.md) | Skeptical migration reviewer | On a copy, new conversation | Check / evidence / status table and verdict: can it be migrated? |

## Flow

1. Run prompt 1 and review the ownership table: every crossing must have an alternative.
2. Run prompt 2 one stage at a time, always with its rollback script, and test it on a copy of the database.
3. Open a new conversation and run prompt 3, which checks counts, owners and the rollback on the copy.

The next step (08 · Connect the services) defines how the services communicate: REST, events with RabbitMQ and contract
tests.
