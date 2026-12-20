#!/bin/bash
# usage: rq.sh <dir>  -> waits for the render lock, then renders video+mix+final
exec flock /home/user/hi-engine2/.render.lock /home/user/hi-engine2/build.sh "$1" video mix final > "$1/build.log" 2>&1
