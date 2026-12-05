# Step 06 · Extract the first microservice

We move from the plan to the execution: we turn the city catalogue into an independent service. **This step does
create code**: each step runs in isolation, on a branch, and is validated. A person reviews between each prompt.

| Step | File | Role | Scope | Result |
|------|------|------|-------|--------|
| 1 | [1-investigate.md](1-investigate.md) | Microservices architect | Read only | What moves, what is duplicated and what is replaced; proposed structure, DTOs and endpoints |
| 2 | [2-execute.md](2-execute.md) | Developer who extracts the service | One branch, one step at a time | Spring Boot project for the catalogue with API, configuration, Dockerfile, HTTP client and tests |
| 3 | [3-validate.md](3-validate.md) | Skeptical reviewer | Read only, new conversation | Check / evidence / status / severity table and verdict: can it be activated? |

## Flow

1. Run prompt 1 and review the report: what moves, what is duplicated and what is replaced by its own dependency.
2. Run prompt 2 in steps: first the project and the API, then the client and finally the tests. One commit per step.
3. Open a new conversation and run prompt 3, which tries to prove that the service is not identical to the module.

The next step (07 · Split the data) splits the database: each service with its own data.
