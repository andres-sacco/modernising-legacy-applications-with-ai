#!/usr/bin/env bash
# PreToolUse hook (Edit|Write): blocks changes to files that must not be edited by hand.
# Exit code 2 blocks the tool call and sends the message of stderr back to Claude.

file_path=$(python3 -c 'import json, sys; print(json.load(sys.stdin).get("tool_input", {}).get("file_path", ""))')
[ -z "$file_path" ] && exit 0

project_dir="${CLAUDE_PROJECT_DIR:-$(pwd)}"
relative_path="${file_path#"$project_dir"/}"

case "$relative_path" in
  twa-flights-monolith/src/main/resources/db/migration/V*.sql)
    if [ -e "$file_path" ]; then
      echo "Existing Flyway migrations are not edited ($relative_path): a database that already applied it fails validation. Create a new migration with the next version number." >&2
      exit 2
    fi
    ;;
  # The contracts of the providers and of the catalog service are generated
  microcks/provider-*-openapi.json|microcks/catalog-openapi.json)
    echo "The Microcks contracts are generated ($relative_path). Change microcks/generate-contracts.py and run: python3 microcks/generate-contracts.py" >&2
    exit 2
    ;;
esac

exit 0
