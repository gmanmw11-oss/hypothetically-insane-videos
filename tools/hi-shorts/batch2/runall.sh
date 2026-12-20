#!/bin/bash
# usage: runall.sh "<steps>" dirs...
steps=$1; shift
for d in "$@"; do (bash /home/user/hi-engine2/build.sh /home/user/hi-shorts/batch2/$d $steps > /home/user/hi-shorts/batch2/$d.log 2>&1 && echo "OK $d" || echo "FAIL $d") ; done
