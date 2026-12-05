# Prompts

Prompts to run with an AI assistant (Claude Code) on this project to modernise the legacy monolith, step by step.
There are ten steps, in order. Each step has a `README.md` with its flow and one file per role, numbered in the order
they run.

## Method: investigate, execute, validate

Each step uses three prompts, each with a different role, so the AI never confirms its own work:

| File | Role |
|------|------|
| `README.md` | Flow of the step and what each prompt produces |
| `1-investigate.md` | Read only: investigates and proposes, citing evidence (file and class) |
| `2-execute.md` | Runs what was approved, within the write scope of the step (`docs/`, `src/test`, one branch...) |
| `3-validate.md` | Skeptical reviewer, in a **new conversation**, without the context of the previous prompts |

**A person reviews between each prompt**: the investigation report is corrected before it is executed, and the
validation table is reviewed before the step is accepted. The code is legacy on purpose: it is characterised before it
is changed, not fixed along the way.

The deliverables of each step go in `docs/<step>/` (for example `docs/01-understand-the-monolith/`), starting with the
report of the investigate prompt in `docs/<step>/investigation-report.md`. The working files the commands produce
(`analysis-*`, `examples/`, database copies and backups) are ignored by git: they are material to attach, not part of
the project.

## Prompt structure

Every prompt follows the same structure, plus a usage tip:

- **Role:** who the AI acts as.
- **Context:** what it receives and what it can rely on.
- **Task:** what it has to do.
- **Constraints:** what it must not do, and how it proves what it says.
- **Format:** the shape of the answer.

The text block in each file is ready to copy and adapt.

## The ten steps

| # | Step | In charge of | Produces |
|---|------|--------------|----------|
| 01 | [Understand the monolith](01-understand-the-monolith/) | Mapping the monolith before deciding anything | Module and dependency map, glossary, APIs and entities, hidden rules in `docs/` |
| 02 | [Find the bounded contexts](02-find-the-bounded-contexts/) | Deciding where to cut the monolith | Bounded contexts, context map and ADR in `docs/` |
| 03 | [Create a safety net](03-create-a-safety-net/) | Protecting the current behaviour before moving code | Characterisation tests in `src/test` |
| 04 | [Prepare the monolith](04-prepare-the-monolith/) | Refactoring into a modular monolith (modifies code) | Modules with public interfaces (`CatalogApi`) and dependency rules |
| 05 | [Plan the migration](05-plan-the-migration/) | Planning the gradual, reversible extraction of the city catalogue | Extraction plan with flags, metrics, rollback criteria and ADR in `docs/` |
| 06 | [Extract the first microservice](06-extract-the-first-microservice/) | Turning the catalogue into an independent service (creates code) | Catalogue service with API, configuration, Dockerfile, HTTP client and tests |
| 07 | [Split the data](07-split-the-data/) | Moving from a shared database to data per service | Migrations per stage with rollback, outbox and FK change to IATA code |
| 08 | [Connect the services](08-connect-the-services/) | Choosing REST or events for each flow | REST client, OpenAPI contract and `CiudadActualizada` event with its consumer |
| 09 | [Activate the new service progressively](09-activate-progressively/) | Moving traffic to the service with feature flags | Metrics, thresholds, alerts, flag with rollback and drill evidence |
| 10 | [Decommission the legacy path](10-decommission-the-legacy/) | Deciding with evidence and closing the old path | Closing checklist, flag and local code removed, tables archived |
