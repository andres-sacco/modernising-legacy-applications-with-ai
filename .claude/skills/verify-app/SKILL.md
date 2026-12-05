---
name: verify-app
description: Builds the monolith, starts the whole stack with Docker (MySQL, Microcks and the app), runs the smoke tests and checks the logs. Use after any change to code, configuration, migrations or Microcks contracts, before considering the task finished, or when the user asks to "verify", "test it", "start the app".
---

# Verify the application end to end

Run the steps in order from the root of the project and report the real result of each one (do not assume it passed
without seeing the output).

1. **Build:** `mvn -q -B clean package -DskipTests`. If it fails, fix the compilation error before going on.
2. **Start the stack:** `docker compose up -d --build`. If you changed `microcks/generate-contracts.py`, regenerate
   the contracts first with `python3 microcks/generate-contracts.py`.
3. **Wait until it is ready** (it can take up to a couple of minutes the first time):
   `for i in $(seq 1 80); do curl -s localhost:8080/api/flights/actuator/health | grep -q UP && break; sleep 3; done`
   If it does not reach `UP`, check `docker logs twa-flights-monolith` and `docker logs microcks-importer`.
4. **Smoke tests:** `./scripts/smoke-test.sh`. All of them must give `OK`.
5. **Test what changed:** if the change touches an endpoint, filter or rule, also make `curl` requests that exercise
   it directly and check the response, not only the status.
6. **Check the logs:** `docker logs twa-flights-monolith 2>&1 | grep -E 'ERROR|WARN' | grep -v 'HHH\|open-in-view'`.
   Some errors are expected because of the random data of the providers (for example
   `Occur an error calculating the flight duration`); any other one must be explained.
7. **Stop the stack:** `docker compose down` (without `-v`).

When finished, summarise what was verified, what failed and how it was solved.
