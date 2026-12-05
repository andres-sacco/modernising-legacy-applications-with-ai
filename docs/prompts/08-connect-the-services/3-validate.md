# Prompt 3: validate

**Role:** skeptical reviewer. Tries to break the integration.

## Prompt

```text
Role: Act as a skeptical reviewer of integrations between services.

Context: Contracts, client, consumer and tests, with the catalogue and the broker available for testing.

Task: Check that every contract has a test, simulate the service going down and test duplicated and out-of-order events.

Constraints: Evidence with file, line or test result. Do not fix anything. Whatever cannot be verified is "not verified".

Format: Table: check, evidence, status and severity, plus a verdict: can the integration be closed?
```

## Tip

Run it in a new conversation. Ask it for concrete tests: stop the catalogue, send the same event twice and send two
updates in reverse order.

```bash
# Catalogue outage with the stack running
docker compose stop <catalog-service>
./scripts/smoke-test.sh
docker compose start <catalog-service>
```

For duplicates and ordering, publish the messages by hand from the RabbitMQ console (http://localhost:15672) or with
`rabbitmqadmin`, repeating the same message identifier and swapping the order of two versions.
