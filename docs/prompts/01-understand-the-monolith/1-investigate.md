# Prompt 1: investigate

**Role:** read only. Discover before deciding.

## Prompt

```text
Role: Act as a senior software architect investigating a legacy flight search and pricing system for a travel agency.

Context: Java/Spring Boot code with per-airline logic, price calculation and a city catalogue. I attach packages, git log and tables.

Task: Without modifying anything: candidate domains, dependencies, tables per module, hidden rules and files that change together.

Constraints: Read only. Every finding cites file and class. Whatever you cannot check in the code is marked as "hypothesis".

Format: Report with: candidate domains, dependencies, data, hidden rules, anti-patterns and open questions for the business.
```

## Tip

Also give it the `jdeps` output and the full `git log` (the project is small) so it can detect logical coupling.
Review the report by hand before moving on to the next prompt.

## Prepare the attachments

From the project root:

```bash
# Packages and dependencies between packages
mvn -q -B clean package -DskipTests
jdeps -verbose:package -filter:none -e 'com\.twa\.flights.*' target/classes > analysis-jdeps.txt

# History: which files change together
git log --name-only --pretty=format:"--- %h %ad %s" --date=short -- . > analysis-git-log.txt

# Tables
cat src/main/resources/db/migration/*.sql > analysis-tables.sql
```

Save the resulting report in `docs/01-understand-the-monolith/investigation-report.md` to review and correct it before
prompt 2.
