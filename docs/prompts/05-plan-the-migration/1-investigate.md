# Prompt 1: investigate

**Role:** read only. Understand what extracting the catalogue involves.

## Prompt

```text
Role: Act as an architect with experience in Strangler Fig and Branch by Abstraction migrations.

Context: Modular monolith, context map from step 02, CatalogApi from step 04 and the test suite from step 03.

Task: Analyse which calls, data and consumers the city catalogue has and what risks extracting it would have.

Constraints: Read only. Every finding cites file and class. Tell external calls from internal ones. Mark hypotheses.

Format: Report with consumers, data it moves, risks and open questions for the team.
```

## Tip

Attach the context map, `CatalogApi` and the list of tests. Ask it to separate external calls (Gateway) from internal
ones (interface), because they are routed differently.

## Prepare the attachments

- The context map from step 02 (in `docs/02-find-the-bounded-contexts/`) and the public interface of the catalogue
  (`CatalogApi`) created in step 04.
- The list of tests from step 03:

```bash
find src/test -name '*Test.java' | sort > analysis-tests.txt
```

Save the resulting report in `docs/05-plan-the-migration/investigation-report.md` to review and correct it before
prompt 2.
