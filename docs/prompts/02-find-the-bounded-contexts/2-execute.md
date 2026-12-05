# Prompt 2: execute

**Role:** writes only in `docs/02-find-the-bounded-contexts/`. Document the approved split without touching code.

## Prompt

```text
Role: Act as the architect who documents the split approved by the team.

Context: The bounded context proposal, already reviewed and corrected by the team, and access to the repository.

Task: Generate in docs/02-find-the-bounded-contexts/ the context map (Mermaid), the glossary per context, the shared entities with their owner and an ADR for the chosen candidate.

Constraints: Do not touch production code or tests. Only create or edit files in docs/02-find-the-bounded-contexts/, with one commit per file.

Format: Markdown files with Mermaid diagrams and, at the end, a summary of what was created.
```

## Tip

An ADR (Architecture Decision Record) records what was decided and why. This prompt only writes documentation: no
code changes.

## Before running it

- Attach the proposal from prompt 1 (`docs/02-find-the-bounded-contexts/investigation-report.md`), **already reviewed
  and corrected** by the team and the business.
- Start from a clean working tree (`git status`), so prompt 3 can compare only what this step generated.
