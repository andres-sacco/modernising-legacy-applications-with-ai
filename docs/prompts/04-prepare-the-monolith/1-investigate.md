# Prompt 1: investigate

**Role:** read only. Measure the crossings and plan.

## Prompt

```text
Role: Act as a specialist in refactoring Java/Spring Boot monoliths, focused on modularisation.

Context: Current packages, dependency matrix (jdeps) and the contexts from step 02: Search, Airlines, Pricing and Catalogue.

Task: Identify cross imports, classes with several responsibilities and shared tables, and propose a refactor plan.

Constraints: Read only. Small, reversible steps, from lowest to highest risk, each with its affected files.

Format: Table of steps: what to move, which interface to create, affected files, risk and how to verify it.
```

## Tip

Attach the jdeps output and the list of contexts from step 02. Ask it to order the steps from least to most risky and
to say how to verify each one.

## Prepare the attachments

- The context map and the glossary per context from step 02 (in `docs/02-find-the-bounded-contexts/`).
- The dependency matrix between packages:

```bash
mvn -q -B clean package -DskipTests
jdeps -verbose:package -filter:none -e 'com\.twa\.flights.*' target/classes > analysis-jdeps.txt
```

Save the resulting plan in `docs/04-prepare-the-monolith/investigation-report.md` to review and correct it before
prompt 2.
