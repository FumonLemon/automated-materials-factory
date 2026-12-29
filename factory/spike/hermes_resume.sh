#!/bin/bash
# M1.1: verify Hermes non-interactive multi-turn keeps one native session.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WS="$ROOT/spike/resume_ws"
DB="${HERMES_HOME:-$HOME/.hermes}/state.db"

rm -rf "$WS"
mkdir -p "$WS"
printf 'turn1 apple\n' > "$WS/a.txt"

OUT1="$(hermes chat --in "$WS" -q "Read a.txt and reply with the fruit name only." -Q 2>&1)"
SID1="$(printf '%s\n' "$OUT1" | sed -n 's/^session_id: //p' | tail -1)"

OUT2="$(hermes chat --resume "$SID1" --in "$WS" -q "What fruit did I ask about before? Reply one word." -Q 2>&1)"
SID2="$(printf '%s\n' "$OUT2" | sed -n 's/^session_id: //p' | tail -1)"

USER_COUNT="$(sqlite3 "$DB" "select count(*) from messages where session_id='$SID1' and role='user';" 2>/dev/null || echo '?')"
CWD="$(sqlite3 "$DB" "select cwd from sessions where id='$SID1';" 2>/dev/null || echo '?')"

echo "== turn 1 =="
printf '%s\n' "$OUT1"
echo "== turn 2 =="
printf '%s\n' "$OUT2"
echo "== checks =="
echo "session_id_1=$SID1"
echo "session_id_2=$SID2"
if [ -n "$SID1" ] && [ "$SID1" = "$SID2" ]; then echo "PASS same_session_id"; else echo "FAIL same_session_id"; fi
if printf '%s\n' "$OUT2" | grep -qi "apple"; then echo "PASS second_turn_remembers"; else echo "FAIL second_turn_remembers"; fi
if [ "$USER_COUNT" = "2" ]; then echo "PASS user_message_count=2"; else echo "FAIL user_message_count=$USER_COUNT"; fi
echo "recorded_cwd=$CWD"
if [ -n "$SID1" ] && [ "$SID1" = "$SID2" ] && printf '%s\n' "$OUT2" | grep -qi "apple" && [ "$USER_COUNT" = "2" ]; then
  echo "result: PASS" | tee "$ROOT/spike/hermes_resume.result"
else
  echo "result: FAIL" | tee "$ROOT/spike/hermes_resume.result"
  exit 1
fi
