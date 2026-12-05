# Prompt 1: investigate

**Role:** read only. Assign owners and find crossings.

## Prompt

```text
Role: Act as a data architect specialised in microservices.

Context: Schema of the shared database, tables per module, queries between modules and the City catalogue already extracted.

Task: Assign an owner to each table and list the foreign keys, joins and accesses that cross boundaries.

Constraints: Read only. Cite the query or the class of each crossing. Mark as hypothesis whatever you cannot check.

Format: Ownership table and list of crossings with risk and alternative (API, event or read copy).
```

## Tip

Attach the schema (DDL), the real queries and the slow query logs if they exist. Each crossing must have an
alternative: API, event or read copy.

## Prepare the attachments

With the database running (`make start-infra` or `docker compose up -d`):

```bash
# Schema (DDL) of the shared database
docker exec flights-db mysqldump --no-data -uroot -pmuppet flights > analysis-ddl.sql

# Real queries: enable Hibernate's SQL log, run some searches and save the log
#   spring.jpa.show-sql=true  (or the variable SPRING_JPA_SHOW_SQL=true in docker-compose.yml)
docker logs twa-flights-monolith > analysis-queries.log 2>&1
```

Save the resulting report in `docs/07-split-the-data/investigation-report.md` to review and correct it before
prompt 2.
