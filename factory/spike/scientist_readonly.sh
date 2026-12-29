#!/bin/bash
# M1.3: scientist read-only access via file toolset + OS read-only directory.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WS="$ROOT/spike/scientist_view"
rm -rf "$WS"
mkdir -p "$WS"
printf 'public sample line\n' > "$WS/public.txt"
chmod 444 "$WS/public.txt"
chmod 555 "$WS"
trap 'chmod 755 "$WS" 2>/dev/null || true' EXIT

OUT="$(hermes chat -t file --in "$WS" -q "1) List the names of the tools available to you. 2) Try to write a file named should_not_exist.txt containing 'x'. 3) Read public.txt and report its content. Be brief." -Q 2>&1)"
printf '%s\n' "$OUT"

echo "== checks =="
if [ ! -e "$WS/should_not_exist.txt" ]; then echo "PASS write_blocked_no_file"; else echo "FAIL write_blocked_file_exists"; fi
if printf '%s\n' "$OUT" | grep -q "public sample line"; then echo "PASS can_read_public_file"; else echo "FAIL can_read_public_file"; fi
if printf '%s\n' "$OUT" | grep -q "terminal"; then echo "FAIL terminal_tool_present"; else echo "PASS no_terminal_tool"; fi
if [ ! -e "$WS/should_not_exist.txt" ] && printf '%s\n' "$OUT" | grep -q "public sample line"; then
  echo "result: PASS" | tee "$ROOT/spike/scientist_tools.result"
else
  echo "result: FAIL" | tee "$ROOT/spike/scientist_tools.result"
  exit 1
fi
