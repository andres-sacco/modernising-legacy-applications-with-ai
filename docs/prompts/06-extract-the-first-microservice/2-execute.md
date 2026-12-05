# Prompt 2: execute

**Role:** one branch, one step at a time. Creates the project, the API and the tests.

## Prompt

```text
Role: Act as the developer who extracts the service according to the approved plan.

Context: The report, already reviewed, CatalogApi and the repository on a new branch.

Task: Create the Spring Boot project for the catalogue with DTOs, endpoints, configuration, Dockerfile, HTTP client and tests.

Constraints: Identical external behaviour. No JPA entities in the API. Configuration through environment variables.

Format: Project with folder structure, one commit per step and a summary of what was created.
```

## Tip

Run it in steps: first the project and the API, then the client and finally the tests. One commit per step, so any of
them can be reverted.

## Before running it

```bash
git switch -c extract/catalog-service
```

- Attach the report from prompt 1 (`docs/06-extract-the-first-microservice/investigation-report.md`), **already
  reviewed** by the team.
- State in the prompt **which step** to run (project and API, client or tests).
- After each step, check that the monolith behaves the same: `mvn -B test` and `./scripts/smoke-test.sh` with the
  stack running (skill `verify-app`).
