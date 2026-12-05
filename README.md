# Modernising Legacy Applications with AI

This repository shows how to modernise a legacy application with an AI assistant (Claude Code). Every step follows the
same three roles, with a person reviewing the result between each prompt:

1. **Investigate** (read only): the assistant analyses the code and writes a report.
2. **Execute** (limited write scope): the assistant does only what was reviewed and approved.
3. **Validate** (in a new conversation): a sceptical reviewer checks the result against the code and the evidence.

The `main` branch is the **starting point**: TWA Flights, a legacy Spring Boot monolith, plus the Claude Code setup
(`CLAUDE.md`, permissions, hooks and the `verify-app` skill in `.claude/`). The
[`final` branch](https://github.com/andres-sacco/modernising-legacy-applications-with-ai/tree/final) has the result
after the ten steps.

## How to follow the steps

1. **Leave the baseline green:** run `make start` in one terminal and `./scripts/smoke-test.sh` in another. All the
   checks must give `OK`, so if something fails later you know it was a change and not the environment.
2. **Open Claude Code at the root of the project**, so it picks up `CLAUDE.md` and the setup in `.claude/`.
3. **Follow the prompts of each step in order** from [docs/prompts/](docs/prompts/README.md): investigate, review and
   correct the report, execute what was approved, and validate in a new conversation. The deliverables of each step
   go in `docs/<slug>/` (for example `docs/01-understand-the-monolith/`).
4. **Review before committing.** Claude does not commit or push unless you ask it to.

---

# TWA Flights - Monolith

Monolithic flight search application. It brings together in a single deployment the logic that used to be split
across `api-clusters`, `api-catalog`, `api-pricing`, `api-itineraries-search`, `api-provider-alpha` and
`api-provider-beta`.

The only exposed functionality is the **cluster search** (itineraries with final price, sorted and paginated).
The city catalog, the markup calculation, the provider search and the simulated providers are internal logic.

## Requirements

- Java 21+
- Maven 3.9+
- Docker

## How to run it

Everything with Docker (database + Microcks + application):

```bash
make start
```

Only the infrastructure (database and Microcks), and the application from the IDE or the command line:

```bash
make start-infra
mvn spring-boot:run
```

| Component            | Port |
|----------------------|------|
| twa-flights-monolith | 8080 |
| MySQL (`flights`)    | 3320 |
| Microcks             | 8585 |

The database connection can be changed with the variables `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER` and
`DB_PASSWORD`. Flyway creates the schema and loads the data on startup.

## Commercial policy administration (Pricing)

Manages the policies that pricing uses to calculate the markup of each airline. Changes apply to new searches
immediately. All the operations require the `X-Api-Key` header (variable `PRICING_API_KEY`, `twa-pricing-local-key`
by default). In Swagger it is in the **pricing** group.

| Method | URL (`/api/flights/pricing/commercial-policies`) | Description                                    |
|--------|--------------------------------------------|------------------------------------------------------|
| GET    | `/` (`?active=true&carrier=AR` optional)   | List sorted by priority                              |
| GET    | `/{id}`                                    | Detail of a policy                                   |
| POST   | `/`                                        | Creates a policy (active by default)                 |
| PUT    | `/{id}`                                    | Replaces the policy, including its airlines          |
| PATCH  | `/{id}/status`                             | Activates or deactivates (`{"active": false}`)       |
| DELETE | `/{id}`                                    | Deletes the policy                                   |
| PUT    | `/{id}/carriers/{carrier}`                 | Adds an airline or changes its percentage (`{"percentage": 3}`) |
| DELETE | `/{id}/carriers/{carrier}`                 | Removes an airline (at least one must remain)        |

```bash
curl -X POST "http://localhost:8080/api/flights/pricing/commercial-policies" \
  -H "X-Api-Key: twa-pricing-local-key" -H "Content-Type: application/json" \
  -d '{"name":"Summer 2027","priority":20,"startDate":"2026-12-01T00:00:00","expireDate":"2027-03-01T00:00:00","carriers":[{"carrier":"AR","percentage":3}]}'
```

When several policies in force include the airline of the itinerary, the one with the highest `priority` applies.
Validation errors: codes `40023` to `40029`; unknown policy or airline: `40403` / `40404`; no API key: `40101`.

## External providers (Microcks)

The Alpha, Beta and Gamma providers are external APIs simulated with [Microcks](https://microcks.io). Their OpenAPI
contracts are in [`microcks/`](microcks) and the `microcks-importer` container loads them when the infrastructure
starts.

| Provider | URL                                                          | Variable              |
|----------|--------------------------------------------------------------|-----------------------|
| Alpha    | `http://localhost:8585/rest/provider-alpha/1.0/itineraries`  | `PROVIDER_ALPHA_HOST` |
| Beta     | `http://localhost:8585/rest/provider-beta/1.0/itineraries`   | `PROVIDER_BETA_HOST`  |
| Gamma    | `http://localhost:8585/rest/provider-gamma/1.0/itineraries`  | `PROVIDER_GAMMA_HOST` |

```bash
# Future dates (today + 60 and + 70 days); the examples in this README use them
read -r DEPARTURE RETURN <<<"$(python3 -c 'import datetime as d; t = d.date.today(); print(t + d.timedelta(days=60), t + d.timedelta(days=70))')"
curl "http://localhost:8585/rest/provider-alpha/1.0/itineraries?origin=BUE&destination=MIA&departureDate=$DEPARTURE&returnDate=$RETURN&adults=1"
```

All of them receive the same parameters, but each one responds with **its own format**, which the application
transforms into the internal itinerary with one mapper per provider (`mapper/provider`):

| Provider | Response format                                                                                       |
|----------|-------------------------------------------------------------------------------------------------------|
| Alpha    | Nested camelCase: `results[].journeys[].flights[]`, ISO dates, fares by `ADT`/`CHD`/`INF`, cabin `Y`/`W`/`C` |
| Beta     | snake_case with a `status`/`data` envelope: `bounds[]` with `direction`, separate date and time, amounts in cents |
| Gamma    | PascalCase: flat `Flights[]` list with `SegmentIndex`/`Sequence`, baggage as text (`1PC23KG`), cabin `ECO`/`PEY`/`BUS` |

The contracts are generated with `python3 microcks/generate-contracts.py`.

Each provider returns itineraries with random airlines, times, stops and fares depending on the cabin (`cabin`); if
`returnDate` is sent it responds with round-trip itineraries, otherwise one-way only. The `amount` parameter is
optional and the connector uses it to limit the response. The Microcks console is at http://localhost:8585.

## API

| Method | URL                                           | Description                          |
|--------|-----------------------------------------------|--------------------------------------|
| GET    | `/api/flights/clusters/itineraries`           | Search for itineraries with price    |
| GET    | `/api/flights/clusters/{id}/itineraries/{itineraryId}` | An itinerary from a previous search |
| *      | `/api/flights/pricing/commercial-policies/**` | Commercial policy administration (see above) |
| GET    | `/api/flights/documentation`                  | Swagger UI                           |
| GET    | `/api/flights/actuator/health`                | Application health                   |

New search (the search rejects past dates, which is why the examples calculate `DEPARTURE` and `RETURN` from today):

```bash
read -r DEPARTURE RETURN <<<"$(python3 -c 'import datetime as d; t = d.date.today(); print(t + d.timedelta(days=60), t + d.timedelta(days=70))')"
curl "http://localhost:8080/api/flights/clusters/itineraries?from=BUE,MIA&to=MIA,BUE&departure=$DEPARTURE,$RETURN&adults=1&children=1&infants=0&amount=10"
```

`amount` is optional: it sets the number of itineraries per page (and the maximum requested from each provider).
If it is not sent, all the itineraries the providers return are given back in a single page.

Sorting (optional, case-insensitive):

| Parameter   | Values                          | Default |
|-------------|---------------------------------|---------|
| `sortBy`    | `PRICE` (total price), `CARRIER` (airline code), `DURATION` (total flight time) | `PRICE` |
| `sortOrder` | `ASC`, `DESC`                   | `ASC`   |

With `CARRIER` and `DURATION`, ties are broken by the lowest price.

```bash
curl "http://localhost:8080/api/flights/clusters/itineraries?from=BUE,MIA&to=MIA,BUE&departure=$DEPARTURE,$RETURN&adults=1&children=0&infants=0&sortBy=DURATION&sortOrder=ASC"
```

Cabin (optional): `cabin` = `ECONOMY` (default), `PREMIUM_ECONOMY` or `BUSINESS`. It changes the fares and the baggage
allowance; each itinerary returns its `cabin` and its `baggage` (`carryOn` and `checked`, with pieces and kilos).

Filters (optional, can be combined):

| Parameter          | Description                                                             | Example    |
|--------------------|-------------------------------------------------------------------------|------------|
| `maxStops`         | Maximum stops per leg (`0` = direct flights only)                       | `0`        |
| `minPrice` / `maxPrice` | Range of the total price of the itinerary                          | `300` / `900` |
| `carriers`         | Only these airlines, comma-separated                                    | `AR,AA`    |
| `excludedCarriers` | Exclude these airlines, comma-separated                                 | `DL`       |
| `departureTime`    | Departure time slot of the outbound flight: `NIGHT` (00-06), `MORNING` (06-12), `AFTERNOON` (12-18), `EVENING` (18-24) | `MORNING` |
| `checkedBaggage`   | `true`: only with checked baggage included; `false`: only without it   | `true`     |

```bash
curl "http://localhost:8080/api/flights/clusters/itineraries?from=BUE,MIA&to=MIA,BUE&departure=$DEPARTURE,$RETURN&adults=1&children=0&infants=0&cabin=BUSINESS&maxStops=0&carriers=AR,AA"
```

The search stores all the itineraries; the filters and the sorting are applied on each request, so they can be
changed while paginating with the same `id`. `pagination.total` gives the number of itineraries that match the filters.

Next page of a previous search (the results are kept for 5 minutes): repeat the same parameters adding `id` (the
value returned by the first search) and `offset` (page number, starting at 0). Each page is sorted by the
`sortBy`/`sortOrder` of that request, so the order can be changed while paginating.

Detail of an itinerary from a previous search (until it expires, 5 minutes), using the `id` of the search and the
`id` of the itinerary. The `id` of the search can be sent as is or URL-encoded:

```bash
curl "http://localhost:8080/api/flights/clusters/{id}/itineraries/{itineraryId}"
```

If the search does not exist or has expired it responds 404 with code `40401`; if the itinerary does not belong to
the search, 404 with code `40402`.

## Structure

```
com.twa.flights
├── controller      Public endpoint and documentation
├── validator       Search validation
├── service         Business logic (clusters, catalog, pricing, search, providers)
├── facade          Access to each provider
├── connector       HTTP clients of the Alpha, Beta and Gamma providers
├── helper          Utilities (ids, duplicates, flight duration)
├── repository      Data access (JPA)
├── specification   Commercial policy queries
├── model           Entities
├── mapper          Conversion of entities and of each provider's responses into the internal itinerary
├── dto / enums     Objects shared between layers (dto/provider: format of each provider)
├── serializer      Serialisation of saved searches
├── job             Cleanup of expired searches
├── configuration   Swagger, Jackson
└── exception       Exceptions and error handling
```

Single database (`flights`):

| Table                        | Use                                        |
|------------------------------|--------------------------------------------|
| `continent`, `country`, `city` | Catalog of cities and time zones         |
| `commercial_policy`, `commercial_policy_carrier` | Markup rules by airline   |
| `cluster_search`             | Search results for pagination (TTL)        |
