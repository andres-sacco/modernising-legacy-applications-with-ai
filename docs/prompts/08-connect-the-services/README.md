# Step 08 · Connect the services

We choose how the services communicate with each other: REST or events with RabbitMQ, with contract tests. **The AI
proposes, the team decides**: each prompt ends with a human review.

| Step | File | Role | Scope | Result |
|------|------|------|-------|--------|
| 1 | [1-investigate.md](1-investigate.md) | Integration architect | Read only | Decision table per flow: REST or event, justification, risk and what happens if the other side fails |
| 2 | [2-execute.md](2-execute.md) | Integration developer | One branch, one step at a time | REST client with timeout and retries, OpenAPI contract and CiudadActualizada event with its consumer |
| 3 | [3-validate.md](3-validate.md) | Skeptical integration reviewer | New conversation | Check / evidence / status / severity table and verdict: can the integration be closed? |

## Flow

1. Run prompt 1 and review the table with the team before generating anything.
2. Run prompt 2 one step per commit: client, contract and event with its consumer.
3. Open a new conversation and run prompt 3, which tries to break the integration with outages, duplicates and
   out-of-order messages.

The next step (09 · Activate the new service progressively) moves the traffic from the local code to the service,
little by little and with feature flags.
