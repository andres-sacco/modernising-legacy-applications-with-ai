# Prompt 2: execute

**Role:** one branch, one step at a time. Generates clients, contracts and events.

## Prompt

```text
Role: Act as the developer who implements the approved integrations.

Context: The reviewed decision table, CatalogApi and the Catalogue service on a new branch.

Task: Generate the REST client with timeout and retries, the OpenAPI contract and the CiudadActualizada event with its consumer.

Constraints: No business logic in the client. Versioned event and idempotent consumer. One step per commit.

Format: Java clients, OpenAPI, JSON schema of the event and a summary of what was created.
```

## Tip

Ask for the event schema with a version field and a unique message identifier, so the consumer can detect duplicates.

## Before running it

```bash
git switch -c integration/catalog
```

- Attach the decision table from prompt 1 (`docs/08-connect-the-services/investigation-report.md`), **already
  reviewed** by the team.
- The current stack has no broker: RabbitMQ has to be added to `docker-compose.yml` and to
  `docker-compose-infrastructure.yml` (for example the `rabbitmq:3-management` image, ports 5672 and 15672).
- The providers already use OpenAPI contracts in Microcks (`microcks/`); the catalogue contract can follow the same
  approach. Microcks also supports AsyncAPI to mock and test the event.
