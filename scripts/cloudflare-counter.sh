#!/bin/sh
# Use the existing Node runtime; keep Wrangler dependencies local to the backend.
set -eu
project_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
if command -v node >/dev/null 2>&1; then
  counter_node=$(command -v node)
else
  counter_node="$project_dir/.venv/lib/python3.9/site-packages/playwright/driver/node"
fi
if [ ! -x "$counter_node" ]; then
  echo 'A supported Node.js runtime is required.' >&2
  exit 1
fi
cd "$project_dir/backend/visitor-counter"
export WRANGLER_SEND_METRICS=false
export WRANGLER_HIDE_BANNER=true
exec "$counter_node" node_modules/wrangler/bin/wrangler.js "$@"
