#!/bin/bash
while pgrep -f "build.sh . video mix final" >/dev/null; do sleep 10; done
for d in 08-what-if-you-could-freeze-time 09-what-if-everyone-spoke-one-language 10-what-if-you-hiccupped-forever; do
  cd /home/user/hi-videos/$d && /home/user/hi-engine/build.sh . video mix final > build.log 2>&1
  echo "$d done" >> /home/user/hi-videos/queue.log
done
