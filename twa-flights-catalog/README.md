# TWA Catalog Service

Catalog of cities, countries and continents (BC4) extracted from the TWA Flights monolith in step 06 (extract the first
microservice), stage 2 of the extraction plan that step 05 writes in `docs/05-plan-the-migration/extraction-plan.md`.
It reads the `continent`, `country` and `city` tables of the **same** `flights` database as the monolith with a
read-only user; the monolith still migrates the schema and the data with Flyway.

## Endpoints

Base: `http://localhost:8081/api/catalog`

| Method and path | Response |
|-----------------|----------|
| `GET /cities/{code}` | `200` with the city · `404` (`40401`) if it does not exist · `503` (`50301`) if the database does not respond |
| `GET /cities?codes=BUE,MIA` | `200` with the cities that exist, in the requested order and without duplicates · `400` without codes (`40001`) or with more than 50 (`40002`) |
| `GET /actuator/health`, `/actuator/info`, `/actuator/metrics` | Actuator |
| `GET /documentation` | Swagger UI |

The JSON of a city is the same as the monolith's `CityDTO` (without `id`):

```json
{"code":"BUE","name":"Buenos Aires","timeZone":"America/Argentina/Buenos_Aires",
 "country":{"code":"AR","name":"Argentina","continent":{"code":"SA","name":"South America"}}}
```

Codes are normalised to upper case and their format is not validated (`MI` or `ABCD` are cities that do not exist,
the same as in the monolith).

## Configuration (environment variables)

| Variable | Default | What for |
|----------|---------|----------|
| `SERVER_PORT` | `8081` | HTTP port |
| `DB_HOST` / `DB_PORT` / `DB_NAME` | `localhost` / `3320` / `flights` | Database of the monolith |
| `DB_USER` / `DB_PASSWORD` | `catalog_reader` / **no default** | Read-only user. `docker/mysql/init` creates it without permissions and the `catalog-db-grants` container grants it `SELECT` only on `continent`, `country` and `city` when the monolith's Flyway creates them. The password comes from `.env` (`./scripts/init-env.sh`); without `DB_PASSWORD` the service does not start |
| `DB_POOL_SIZE` | `5` | Hikari connections (the MySQL is shared with the monolith) |
| `SERVER_THREADS_MIN` / `SERVER_THREADS_MAX` | `10` / `50` | Jetty threads |
| `CATALOG_MAX_CODES` | `50` | Maximum number of codes in `GET /cities?codes=` |
| `CATALOG_COPY_ENABLED` | `false` | Copy of the catalog in the service's own `catalog` database (step 07, split the data). When `true` the service migrates that database with its own Flyway (`db/copy`) and the publisher applies the events of `flights.catalog_outbox`. Reads still come from `flights`. `docker-compose.yml` turns it on |
| `CATALOG_COPY_DB_HOST` / `CATALOG_COPY_DB_PORT` / `CATALOG_COPY_DB_NAME` | those of `DB_HOST` / `DB_PORT` / `catalog` | The service's own database |
| `CATALOG_COPY_DB_USER` / `CATALOG_COPY_DB_PASSWORD` | `catalog_writer` / **no default** | Owner of the `catalog` database (created by `docker/mysql/init/02-create-catalog-database.sh`). The password comes from `.env` |
| `CATALOG_COPY_PUBLISHER_DELAY_MS` / `CATALOG_COPY_PUBLISHER_SETTLE_MS` / `CATALOG_COPY_PUBLISHER_BATCH_SIZE` | `1000` / `2000` / `100` | Pause between runs of the publisher, minimum age of an event before publishing it, and events per run |

## Catalog copy and outbox (step 07, split the data)

- The monolith writes every change to `continent`, `country` and `city` into `flights.catalog_outbox` with triggers, in
  the same transaction (`V1.11`). The migration also enqueues all the existing rows.
- `CatalogOutboxPublisher` reads the outbox in order and applies each event to the `catalog` database with an upsert by
  id, in the same transaction as the checkpoint (`outbox_checkpoint`). Applying an event twice gives the same result; if
  one fails, the publisher stops there and retries in the next run.
- Metrics: `catalog.outbox.pending` (events not applied yet) and `catalog.outbox.lag` (delay of each applied event).
- Rollback: `CATALOG_COPY_ENABLED=false`. To delete the copy, run
  `src/main/resources/db/rollback/U1.0__create_catalog_copy_tables.sql` on the `catalog` database; when the flag is
  turned on again the copy is rebuilt from the first event.

## Commands

From the root of the repository:

```bash
mvn -q -B -pl twa-flights-catalog clean package -DskipTests   # build
mvn -B -pl twa-flights-catalog test                           # tests (needs Docker: MySQL from Testcontainers)
make run-catalog                                              # with make start-infra running
```

## Docker

The `Dockerfile` copies the jar from `target/`, like the monolith's: `mvn -q -B clean package -DskipTests` from the
root builds both and `docker compose up -d --build` starts this service (`twa-flights-catalog`, port 8081). It starts
after the monolith is healthy, because the monolith's Flyway creates the tables.
