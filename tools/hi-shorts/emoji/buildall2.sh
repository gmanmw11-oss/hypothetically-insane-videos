#!/bin/bash
cd /home/user/hi-shorts/emoji
for d in 02-* 03-* 04-* 05-* 06-* 07-* 08-* 09-* 10-* 11-*; do
  (bash /home/user/hi-engine2/build.sh $d voice check video mix final > $d/build.log 2>&1 && echo "$d ok") || echo "$d FAILED"
done
