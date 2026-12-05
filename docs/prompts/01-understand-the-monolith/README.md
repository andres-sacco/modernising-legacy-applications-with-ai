# Step 01 · Understand the monolith

Three prompts, three roles: investigate, execute and validate separately. Keeping the roles apart stops the AI from
confirming its own work: **a person reviews between each prompt**.

| Step | File | Role | Scope | Result |
|------|------|------|-------|--------|
| 1 | [1-investigate.md](1-investigate.md) | Architect who investigates | Read only | Report: domains, dependencies, data, hidden rules, anti-patterns and questions for the business |
| 2 | [2-execute.md](2-execute.md) | Architect who documents | Writes only in `docs/01-understand-the-monolith/` | Module map, glossary, catalogue of APIs and entities, hidden rules (Markdown + Mermaid) |
| 3 | [3-validate.md](3-validate.md) | Skeptical reviewer | Read only, new conversation | Claim / evidence / status table and final verdict |

## Flow

1. Run prompt 1 and review the report by hand: correct whatever is wrong and answer the open questions.
2. Run prompt 2 with the corrected report. It only generates documentation in `docs/01-understand-the-monolith/`,
   with one commit per file.
3. Open a new conversation and run prompt 3. Review its table and fix anything marked as incorrect or not verified
   before accepting the map.

The map left in `docs/01-understand-the-monolith/` is the basis for the next step (02 · Find the bounded contexts),
where we decide where to cut the monolith.
