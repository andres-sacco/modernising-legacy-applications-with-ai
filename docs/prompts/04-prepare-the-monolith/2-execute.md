# Prompt 2: execute

**Role:** one branch, one step at a time. Moves code and creates interfaces.

## Prompt

```text
Role: Act as the developer who applies the refactor plan approved by the team.

Context: The plan, already reviewed, the repository on a new branch and the current test suite.

Task: Run only the given step: move the classes, create the module's public interface and replace the direct imports.

Constraints: One step at a time. No changes to behaviour or logic. Compile and run the tests before each commit.

Format: One commit per step with a clear message and a summary of the files moved and the tests run.
```

## Tip

Run it once for each step of the plan, never the whole plan. If a step fails, discard the commit and go back to the
previous one.

## Before running it

```bash
git switch -c refactor/modular-monolith
```

- State in the prompt **which step number** of the approved plan (`docs/04-prepare-the-monolith/investigation-report.md`)
  it has to run.
- Record the allowed dependencies between modules (which module may use which public interface) in
  `docs/04-prepare-the-monolith/dependency-rules.md`, and update it whenever a step changes them.
- Verify each step with the characterisation tests from step 03 (create a safety net) and with the smoke tests against
  the running stack (skill `verify-app`):

```bash
mvn -B test
docker compose up -d --build
./scripts/smoke-test.sh
docker compose down
```
