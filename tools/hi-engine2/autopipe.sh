#!/bin/bash
# usage: autopipe.sh dir...  (absolute dirs) waits for each voice, checks anchors, writes sheet, renders in order
for d in "$@"; do
  V=$(dirname "$d")/voice.done; n=$(basename "$d")
  until grep -q "^$n total" "$V" 2>/dev/null; do sleep 20; done
  if (cd "$d" && /home/user/hi-engine2/build.sh . check > check.log 2>&1 && grep -q "anchors ok" check.log); then
    (cd "$d" && /home/user/hi-engine2/build.sh . sheet >> check.log 2>&1)
    echo "$n RENDER" >> /home/user/hi-engine2/autopipe.log
    /home/user/hi-engine2/rq.sh "$d"
    echo "$n DONE $(ls $d/*.mp4 | grep -v silent)" >> /home/user/hi-engine2/autopipe.log
  else
    echo "$n CHECKFAIL" >> /home/user/hi-engine2/autopipe.log
  fi
done
