# Prompt 2: execute

**Role:** writes only in `src/test`. Generate the tests without touching production code.

## Prompt

```text
Role: Act as the developer who writes the test net approved by the team.

Context: The list of behaviours, already reviewed, the code of the modules and recorded responses from the airlines.

Task: Generate JUnit 5 characterisation tests that document the current behaviour, one module at a time and by risk.

Constraints: Do not fix bugs or change production code. Stubs only for external systems. Pin dates and data.

Format: Test classes in src/test, one commit per module and a table with the cases covered.
```

## Tip

Use recorded airline responses with WireMock. Run it module by module and run each test against the current system:
they must pass.

To pin dates without touching production: the validator uses `LocalDate.now()` and does not receive a `Clock`, so
injecting one would be a production code change. In each test, calculate the search dates relative to today (for
example, today + 60 days). The recorded responses can have fixed dates, because the validator only looks at the date
of the request. If the team decides to inject a `Clock`, that is a separate refactor, with its own commit and review.

The `pom.xml` only includes `spring-boot-starter-test`: WireMock (and H2 or Testcontainers, if the tests start the
Spring context without the stack's MySQL) are added as dependencies with `<scope>test</scope>`, without touching
production code.

## Before running it

- Attach the list from prompt 1 (`docs/03-create-a-safety-net/investigation-report.md`), **already reviewed** with the
  business.
- The recorded airline responses can be obtained directly from Microcks (`make start-infra`). Each provider responds
  in its own format:

```bash
mkdir -p src/test/resources/providers
read -r OUTBOUND INBOUND <<<"$(python3 -c 'import datetime as d; t = d.date.today(); print(t + d.timedelta(days=60), t + d.timedelta(days=70))')"
Q="origin=BUE&destination=MIA&departureDate=$OUTBOUND&returnDate=$INBOUND&adults=1&children=1&infants=1"
for p in alpha beta gamma; do
  curl -s "http://localhost:8585/rest/provider-$p/1.0/itineraries?$Q" > src/test/resources/providers/$p-ida-y-vuelta.json
done
```

- The file names `providers/<provider>-ida-y-vuelta.json` (round trip) are kept as they are: the test support code
  (`ProviderStubs`) loads them by that name.
- To run the tests: `mvn -B test`.
