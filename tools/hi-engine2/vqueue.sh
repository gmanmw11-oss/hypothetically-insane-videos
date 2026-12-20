#!/bin/bash
# usage: vqueue.sh dir...   (waits for other voice runs, then records each)
while pgrep -f "hi-engine2/voice.py" >/dev/null; do sleep 5; done
for d in "$@"; do cd ${VDIR:-/home/user/hi-videos2}/$d && python3 /home/user/hi-engine2/voice.py > voice.log 2>&1; echo "$d $(tail -1 voice.log)" >> ${VDIR:-/home/user/hi-videos2}/voice.done; done
