#!/bin/bash
# usage: vloop.sh absdir...  records each now (no waiting), appends to <parent>/voice.done
for d in "$@"; do cd "$d" && python3 /home/user/hi-engine2/voice.py > voice.log 2>&1; echo "$(basename $d) $(tail -1 voice.log)" >> "$(dirname $d)/voice.done"; done
