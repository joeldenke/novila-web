#!/usr/bin/env bash
# Stop hook: in a cloud session Claude may only end its turn when the site builds (tools/site/build_site.py, the same
# step as the `Website` workflow). Exit 2 sends Claude back with the errors on stderr; any other exit counts as a
# broken hook, so a failure is turned into 2. After three failed tries in a row it lets Claude stop with a notice.
[ "${CLAUDE_CODE_REMOTE:-}" = "true" ] || exit 0
cd "${CLAUDE_PROJECT_DIR:-$(dirname "$0")/../..}" || exit 2
tries=/tmp/novila-web-on-stop.tries
if python3 tools/site/build_site.py > /tmp/novila-web-on-stop.log 2>&1 < /dev/null; then
  rm -f "$tries"
  exit 0
fi
echo try >> "$tries"
if [ "$(wc -l < "$tries")" -gt 3 ]; then
  rm -f "$tries"
  echo '{"systemMessage": "tools/site/build_site.py is still failing after three tries"}'
  exit 0
fi
echo "tools/site/build_site.py failed:" >&2
tail -n 80 /tmp/novila-web-on-stop.log | tail -c 8000 >&2
echo "If the build is wrong or you can't reach something, don't work around it. Say what's blocking you." >&2
echo "Build failed"
exit 2
