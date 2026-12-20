#!/bin/bash
# Run after the "voice" step: adds the creepy echo to the fake mom's line (audio/s0_1.mp3).
cd "$(dirname "$0")"; f=audio/s0_1.mp3; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)
cp $f audio/s0_1_dry.mp3
ffmpeg -loglevel error -y -i audio/s0_1_dry.mp3 -af "aecho=0.8:0.7:90|180:0.45|0.25,lowpass=f=5000" -t $d $f
