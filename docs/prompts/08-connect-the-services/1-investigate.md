# Prompt 1: investigate

**Role:** read only. Decide REST or event per flow.

## Prompt

```text
Role: Act as a microservices integration architect with Spring Boot and RabbitMQ.

Context: The flows between the City catalogue and the monolith (Search and Pricing), with their data and consumers.

Task: Classify each flow as REST or event, justify it and state what fails if the other side does not respond.

Constraints: Read only. Each flow cites file and class. Minimise the temporal coupling between services.

Format: Decision table per flow: type, justification, risk and what happens if the other service fails.
```

## Tip

Ask it to justify each decision with the question "does it need the response to continue?". Review the table with the
team before generating anything.

## Prepare the attachments

- The ownership and crossings report from step 07 (`docs/07-split-the-data/investigation-report.md`) and the
  extraction diff from step 06.
- The current calls from the monolith to the catalogue:

```bash
git diff --stat main...HEAD
```

Save the resulting decision table in `docs/08-connect-the-services/investigation-report.md` to review and correct it
before prompt 2.
