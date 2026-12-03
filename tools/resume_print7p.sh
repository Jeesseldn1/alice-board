cd /workspace/noizat-hunt
while kill -0 246621 2>/dev/null; do sleep 60; done
[ -f FOUND_SECRET.txt ] && exit 0
kill -CONT 246063 246062 108315 2>/dev/null
echo "resumed $(date)" >> resume_print7p.log
