Copy **only for the tests** of the monolith's catalog migrations (`src/main/resources/db/migration` V1.0, V1.1 and
V1.5). The service does not run Flyway: the monolith owns the schema and the data until the service has its own
database (stage 7 of the extraction plan). If the monolith adds a catalog migration, copy it here.
