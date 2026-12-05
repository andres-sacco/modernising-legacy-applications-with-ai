# Prompt 1: investigate

**Role:** read only. Decide what to protect first.

## Prompt

```text
Role: Act as a QA engineer who is an expert in testing legacy Java/Spring Boot systems.

Context: Search, Airlines, Pricing and Catalogue modules identified in step 02, with real examples of inputs and responses.

Task: Identify the behaviours to protect, order them by risk and point out what makes them hard to test.

Constraints: Read only. Do not write tests yet. Each behaviour cites file and class; whatever cannot be checked is a "hypothesis".

Format: Table: behaviour, module, risk, test type (characterisation, integration or contract) and difficulty.
```

## Tip

Attach real examples of searches and quotes, and the logs if they exist. Review the list with someone from the
business: they know which flows must not fail.

## Prepare the attachments

With the stack running (`docker compose up -d --build`), record real examples of inputs and responses:

```bash
mkdir -p examples
B=http://localhost:8080/api/flights/clusters/itineraries
# Future dates (today + 60 and + 70 days): the search rejects past dates
read -r OUTBOUND INBOUND <<<"$(python3 -c 'import datetime as d; t = d.date.today(); print(t + d.timedelta(days=60), t + d.timedelta(days=70))')"
curl -s "$B?from=BUE,MIA&to=MIA,BUE&departure=$OUTBOUND,$INBOUND&adults=2&children=1&infants=1&amount=5" > examples/search-round-trip.json
curl -s "$B?from=BUE&to=SCL&departure=$OUTBOUND&adults=1&children=0&infants=0&cabin=BUSINESS" > examples/search-one-way-business.json
curl -s "$B?from=BUE&to=XXX&departure=$OUTBOUND&adults=1&children=0&infants=0" > examples/search-invalid-city.json
docker logs twa-flights-monolith > examples/logs.txt 2>&1
```

The `examples/` folder is ignored by git: it is material to attach, not part of the project.

Save the resulting list in `docs/03-create-a-safety-net/investigation-report.md` to review and correct it before
prompt 2.
