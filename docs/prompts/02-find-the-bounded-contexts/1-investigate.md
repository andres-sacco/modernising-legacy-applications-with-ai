# Prompt 1: investigate

**Role:** read only. Propose contexts with evidence.

## Prompt

```text
Role: Act as a domain architect (DDD) analysing a legacy flight search and pricing system.

Context: Map from step 01: Search, Airlines, Pricing and City catalogue modules, with dependencies, tables and git log.

Task: Propose candidate bounded contexts with their language, entities, own data, cohesion and coupling.

Constraints: Read only. Justify each boundary with evidence (file and class). Mark as hypothesis whatever you cannot check.

Format: Table of candidates with cohesion, coupling and evidence, plus shared entities and open questions.
```

## Tip

Attach the map from step 01 and the git log. Ask it to explain what it discarded and why. Review the proposal with
someone from the business before continuing.

## Prepare the attachments

- The map generated in step 01 (the files in `docs/01-understand-the-monolith/`).
- The change history:

```bash
git log --name-only --pretty=format:"--- %h %ad %s" --date=short -- . > analysis-git-log.txt
```

Save the resulting proposal in `docs/02-find-the-bounded-contexts/investigation-report.md` to review and correct it
before prompt 2.
