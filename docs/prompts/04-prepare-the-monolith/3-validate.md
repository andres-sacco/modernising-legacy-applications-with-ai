# Prompt 3: validate

**Role:** skeptical reviewer. Verifies that nothing changed.

## Prompt

```text
Role: Act as a skeptical reviewer: your job is to prove that the refactor did not change the behaviour.

Context: The branch diff, the approved plan and the test results before and after.

Task: Check that code was only moved, that no cross imports remain and that the public interfaces are minimal and respected.

Constraints: Evidence with file and line. Do not fix anything. Whatever you cannot verify is marked as "not verified".

Format: Table: check, evidence and status (verified, not verified, incorrect), plus a verdict on the merge.
```

## Tip

Run it in a new conversation. Complement it with an ArchUnit or Spring Modulith rule that fails if anyone imports an
internal class of another module again, following `docs/04-prepare-the-monolith/dependency-rules.md`.

```bash
# Diff of the branch against the base branch
git diff --stat main...HEAD
git diff main...HEAD > analysis-diff-refactor.txt

# Dependencies between packages after the refactor
mvn -q -B clean package -DskipTests
jdeps -verbose:package -filter:none -e 'com\.twa\.flights.*' target/classes > analysis-jdeps-after.txt
```
