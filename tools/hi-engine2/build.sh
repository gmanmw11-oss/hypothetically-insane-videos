#!/bin/bash
# usage: build.sh <video dir> <step...>   steps: voice sheet video mix final
set -e
E=/home/user/hi-engine2; D=$1; shift; cd "$D"
cat $E/lib_head.py $E/jlib.py $E/engine.py > render.py
for s in "$@"; do case $s in
 voice) python3 $E/voice.py ;;
 check) python3 $E/check.py ;;
 sheet) python3 render.py sheet ;;
 events) python3 render.py ;;
 video) python3 render.py video ;;
 mix) python3 render.py >/dev/null && python3 $E/mix.py && python3 $E/levels.py ;;
 final) ffmpeg -y -loglevel error -i video_silent.mp4 -i audio/mix.wav -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -shortest "$(basename "$(pwd)" | sed 's/^[0-9]*-//').mp4"; ls -la *.mp4 ;;
esac; done
