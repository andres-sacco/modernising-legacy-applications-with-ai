# TWA Flights - Monolith

Monolithic flight search application (Spring Boot 3.2, Java 21, MySQL, Flyway). It is the **legacy** system of this
repository, which shows how to modernise it with AI: it will be analysed, covered with tests, modularised and migrated
to microservices. The README has the complete functional documentation (endpoints, parameters, providers).

## Working rules

- **It is legacy on purpose.** Do not "fix", refactor or modernise code that is not part of the request, even if it
  looks like a bug or a bad design: the current behaviour is what gets characterised and migrated. If you find
  something odd, mention it in the answer instead of changing it.
- **Follow the existing style:** packages by technical layer (`controller`, `service`, `repository`, `helper`...),
  POJOs with getters/setters, constructor injection with `@Autowired`, SLF4J `LOGGER`, Guava `Lists`/`Maps`,
  Swagger documentation in the interfaces of `controller/documentation`. Records are only used in `dto/provider`.
- **Flyway migrations:** never edit or rename an existing one; schema or data changes go in a new
  `src/main/resources/db/migration/V1.<n>__description.sql` (next free number). A hook blocks the edit.
- **Microcks contracts of the providers** (`microcks/provider-*-openapi.json`): they are generated. Change
  `microcks/generate-contracts.py` and regenerate them with `python3 microcks/generate-contracts.py`. A hook blocks
  direct edits.
- **Documentation:** `docs/prompts/` are the prompts of each step and are not modified. The deliverables of each step
  go in `docs/<slug>/` (see `docs/prompts/README.md`).
- Do not add tests unless asked (the safety net is one of the steps). Do not commit or push unless asked.

## Commands

```bash
mvn -q -B clean package -DskipTests          # compile and package
make start-infra                             # MySQL (3320) + Microcks (8585) to run from the IDE
mvn spring-boot:run                          # the app at http://localhost:8080/api/flights
docker compose up -d --build                 # the whole stack: MySQL + Microcks + importer + app
./scripts/smoke-test.sh                      # smoke tests against the running stack
docker compose down                          # stop the stack (the database does not persist between runs)
python3 microcks/generate-contracts.py       # regenerate the provider contracts
```

A change is not finished until it compiles and passes `./scripts/smoke-test.sh` with the stack running (skill
`verify-app`). If the change adds or modifies an endpoint, also test it with `curl` and check
`docker logs twa-flights-monolith` for `ERROR`.

To kill the app run with `java -jar`, save the PID when launching it; `pkill -f <jar>` also kills the shell that runs
the command.

## Quick map

- **Public API:** `GET /api/flights/clusters/itineraries` (search, filters, sorting, pagination) and
  `GET /api/flights/clusters/{id}/itineraries/{itineraryId}`.
- **Pricing administration:** `/api/flights/pricing/commercial-policies/**`, requires the `X-Api-Key` header
  (`PRICING_API_KEY`, locally `twa-pricing-local-key`).
- **Swagger:** `/api/flights/documentation` (groups `default` and `pricing`). **Actuator:** `/api/flights/actuator/health`.
- **Search flow:** `ClustersController` → `AvailabilityRequestValidator` → `ClustersService` →
  `ItinerariesSearchService` (providers in parallel via `facade/*`) → `PricingService` → `ClustersRepositoryImpl`
  (search saved in `cluster_search` with TTL) → filters and sorting (`helper/ItineraryFilterHelper`,
  `helper/ItinerarySortHelper`).
- **Alpha/Beta/Gamma providers:** external APIs simulated in Microcks, each with its own format. `connector/*Connector`
  does the HTTP call and `mapper/provider/*ItineraryMapper` translates into the internal `ItineraryDTO`.
- **Single `flights` database:** catalog (`continent`, `country`, `city`), pricing (`commercial_policy`,
  `commercial_policy_carrier`) and searches (`cluster_search`).
