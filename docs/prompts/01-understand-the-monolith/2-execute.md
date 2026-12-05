# Prompt 2: execute

**Role:** writes only in `docs/01-understand-the-monolith/`. Generate the map without touching production code.

## Prompt

```text
Role: Act as the architect who documents the investigation so the team can use it as the basis for the migration.

Context: The investigation report, already reviewed and corrected by the team, and access to the repository.

Task: Generate in docs/01-understand-the-monolith/ the module and dependency map, the domain glossary, the catalogue of APIs and entities and the list of hidden rules.

Constraints: Do not touch production code or tests. Only create or edit files in docs/01-understand-the-monolith/, with one small commit per file.

Format: Markdown files with Mermaid diagrams and, at the end, a summary of the files created.
```

## Tip

Ask for small, separate commits so any file can be reverted on its own. This prompt only writes documentation: no
code changes in this step.

## Before running it

- Attach the report from prompt 1 (`docs/01-understand-the-monolith/investigation-report.md`), **already reviewed and
  corrected** by a person.
- Start from a clean working tree (`git status`), so prompt 3 can compare only what this step generated.
- The hidden rules go in `docs/01-understand-the-monolith/hidden-rules.md`.
