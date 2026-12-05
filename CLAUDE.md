# TWA Flights - Monolith

Monolithic flight search application (Spring Boot 3.2, Java 21, MySQL, Flyway). It is the **legacy** system of
"Modernising Legacy Applications with AI": it is analysed, modularised, covered with tests and migrated to
microservices. The README of `twa-flights-monolith/` has the complete functional documentation (endpoints, parameters,
providers).

## Repository structure

- `twa-flights-monolith/`: the monolith (Maven project, `src/`, `Dockerfile`). The paths in this file that start
  with `src/` are relative to this folder.
- `twa-flights-catalog/`: the catalog service extracted in step 06 (port 8081, `/api/catalog`).
- Root: aggregator `pom.xml` (`mvn` from the root builds and tests both), `docker-compose*.yml`, `Makefile`,
  `scripts/`, `microcks/`, `observability/`, `docker/` (MySQL init) and `docs/`.
- The prompts in `docs/prompts/` use paths such as `src/main/java` or `target/classes`: those commands run inside
  `twa-flights-monolith/`.

## Working rules

- **It is legacy on purpose.** Do not "fix", refactor or modernise code that is not part of the request, even if it
  looks like a bug or a bad design: the current behaviour is what gets characterised and migrated. If you find
  something odd, mention it in the answer instead of changing it.
- **Respect the existing style:** packages by technical layer (`controller`, `service`, `repository`, `helper`...),
  POJOs with getters/setters, constructor injection with `@Autowired`, SLF4J `LOGGER`, Guava `Lists`/`Maps`, Swagger
  documentation in the interfaces of `controller/documentation`. Records are only used in `dto/provider`.
- **Flyway migrations:** never edit or rename an existing one; schema or data changes go in a new
  `twa-flights-monolith/src/main/resources/db/migration/V1.<n>__description.sql` (next free number). A hook blocks the
  edit.
- **Microcks contracts** (`microcks/provider-*-openapi.json` and `microcks/catalog-openapi.json`): they are generated.
  Change `microcks/generate-contracts.py` and regenerate them with `python3 microcks/generate-contracts.py`. A hook
  blocks direct edits. The catalog one comes from the seed migrations of the monolith and is the contract verified by
  the tests of the service and of the monolith's client: if a catalog value changes, regenerate it.
- **Documentation:** `docs/prompts/` holds the prompts of each step and is not modified. The deliverables of each step
  go in `docs/<slug>/`, the same slug as its prompts folder (for example
  `docs/01-understand-the-monolith/hidden-rules.md`).
- Do not add tests unless asked (the safety net is built in step 03). Do not commit or push unless asked.

## Commands

```bash
mvn -q -B clean package -DskipTests          # build and package the monolith and the catalog
mvn -B -pl twa-flights-monolith test         # tests of a single project (the monolith runs the suite in both
                                             # catalog modes; -DskipCatalogRemoteTests skips REMOTE)
make start-infra                             # MySQL (3320) + Microcks (8585) to run from the IDE
make run-monolith                            # the app at http://localhost:8080/api/flights
make run-catalog                             # the catalog at http://localhost:8081/api/catalog
./scripts/init-env.sh                        # creates .env with the catalog password (once, before compose)
docker compose up -d --build                 # the whole stack: MySQL + Microcks + importer + 2 instances of the app
                                             # behind flights-lb (8080) + catalog
make start-observability                     # the stack + Prometheus (9090), Alertmanager (9093) and Grafana (3000)
make test-observability                      # tests of the rollout alerts (promtool)
./scripts/smoke-test.sh                      # smoke tests against the running stack
docker compose down                          # stop the stack (the database does not persist between runs)
python3 microcks/generate-contracts.py       # regenerate the provider contracts
```

A change is not finished until it builds and passes `./scripts/smoke-test.sh` with the stack running (skill
`verify-app`). If the change adds or modifies an endpoint, also try it with `curl` and check
`docker logs twa-flights-monolith` and `docker logs twa-flights-monolith-2` for `ERROR`.

To kill the app started with `java -jar`, save the PID when you launch it; `pkill -f <jar>` also kills the shell that
runs the command.

## Quick map

- **Public API:** `GET /api/flights/clusters/itineraries` (search, filters, sorting, pagination) and
  `GET /api/flights/clusters/{id}/itineraries/{itineraryId}`.
- **Pricing administration:** `/api/flights/pricing/commercial-policies/**`, requires the `X-Api-Key` header
  (`PRICING_API_KEY`, locally `twa-pricing-local-key`).
- **Swagger:** `/api/flights/documentation` (groups `default` and `pricing`).
  **Actuator:** `/api/flights/actuator/health`.
- **Search flow:** `ClustersController` → `AvailabilityRequestValidator` → `ClustersService` →
  `ItinerariesSearchService` (providers in parallel via `facade/*`) → `PricingService` → `ClustersRepositoryImpl`
  (search saved in `cluster_search` with TTL) → filters and sorting (`helper/ItineraryFilterHelper`,
  `helper/ItinerarySortHelper`).
- **Providers Alpha/Beta/Gamma:** external APIs simulated in Microcks, each with its own format. `connector/*Connector`
  does the HTTP and `mapper/provider/*ItineraryMapper` translates to the internal `ItineraryDTO`.
- **Single `flights` database:** catalog (`continent`, `country`, `city`), pricing (`commercial_policy`,
  `commercial_policy_carrier`) and searches (`cluster_search`).
