# Prompt 3: validate

**Role:** skeptical reviewer. Tries to make it fail.

## Prompt

```text
Role: Act as a skeptical reviewer: your job is to prove that the service is not identical to the module.

Context: The service, the original module, the characterisation tests and the branch diff.

Task: Compare the responses of both, test timeouts and outages, and look for hard-coded credentials, exposed entities and happy-path-only tests.

Constraints: Evidence with file and line. Do not fix anything. Whatever you cannot verify stays "not verified".

Format: Table: check, evidence, status and severity, plus a verdict: can it be activated?
```

## Tip

Run it in a new conversation. Complement it by starting the service on its own, without the monolith, and stopping it
to see how Search reacts.

```bash
git diff --stat main...HEAD
git diff main...HEAD > analysis-diff-extraction.txt

# With the stack running: stop the catalogue service and see how the search reacts
docker compose stop <catalog-service>
./scripts/smoke-test.sh
docker compose start <catalog-service>
```
