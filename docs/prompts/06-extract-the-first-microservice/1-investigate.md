# Prompt 1: investigate

**Role:** read only. Understand what moves and what does not.

## Prompt

```text
Role: Act as a microservices architect specialised in Spring Boot.

Context: City catalogue module, CatalogApi, its tables, its consumers (Search and Pricing) and the test suite.

Task: Identify which classes, configuration and dependencies belong to the catalogue and which it shares with the monolith.

Constraints: Read only. Cite file and class for each dependency. Tell what moves, what is duplicated and what is replaced.

Format: Report with proposed structure, DTOs, endpoints and list of dependencies to resolve.
```

## Tip

Attach `CatalogApi`, the classes of the module and the jdeps output. Ask it to separate what moves, what is duplicated
and what must be replaced by its own dependency.

## Prepare the attachments

- The public interface of the catalogue (`CatalogApi`, created in step 04) and the classes of the module.
- The extraction plan from step 05 (`docs/05-plan-the-migration/extraction-plan.md`).
- The jdeps output and the catalogue tables:

```bash
mvn -q -B clean package -DskipTests
jdeps -verbose:package -filter:none -e 'com\.twa\.flights.*' target/classes > analysis-jdeps.txt
cat src/main/resources/db/migration/*.sql > analysis-tables.sql
find src/test -name '*Test.java' | sort > analysis-tests.txt
```

Save the resulting report in `docs/06-extract-the-first-microservice/investigation-report.md` to review and correct it
before prompt 2.
