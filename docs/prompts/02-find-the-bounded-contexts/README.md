# Step 02 · Find the bounded contexts

With the map from step 01 (understand the monolith), we now decide where to cut. Three prompts, three roles: **the AI
proposes, the team decides**. Each prompt ends with a human review.

| Step | File | Role | Scope | Result |
|------|------|------|-------|--------|
| 1 | [1-investigate.md](1-investigate.md) | Domain architect (DDD) | Read only | Candidate bounded contexts with evidence, cohesion and coupling |
| 2 | [2-execute.md](2-execute.md) | Architect who documents | Writes only in `docs/02-find-the-bounded-contexts/` | Context map (Mermaid), glossary per context, shared entities with their owner and an ADR |
| 3 | [3-validate.md](3-validate.md) | Skeptical reviewer | Read only, new conversation | Boundary / finding / evidence / severity / recommendation table |

## Flow

1. Run prompt 1 and review the proposal with someone from the business: a boundary that makes no business sense is a
   wrong boundary.
2. Run prompt 2 with the corrected proposal. It only generates documentation in `docs/02-find-the-bounded-contexts/`,
   with one commit per file.
3. Open a new conversation and run prompt 3, which tries to refute each boundary by walking through a search and a
   quote.

The next step (03 · Create a safety net) protects the current behaviour of those contexts with tests before any code
is moved.
