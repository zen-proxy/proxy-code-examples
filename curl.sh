#!/usr/bin/env bash
# One request through an authenticated proxy with curl.
#
#   export PROXY_URL="http://USERNAME:PASSWORD@HOST:PORT"
#   bash curl.sh
set -euo pipefail

TEST_URL="${TEST_URL:-https://ipinfo.io/json}"

# -x sets the proxy. curl reads the username and password from the URL.
curl --silent --show-error --fail --max-time 30 -x "$PROXY_URL" "$TEST_URL"
echo

# Something wrong? Add -v and look for "407" (wrong login) or "Connection refused" (wrong host or port).
