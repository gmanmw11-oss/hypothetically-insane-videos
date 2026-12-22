set -e
cd /tmp/claude-0/s/881985133719/scratchpad/v2; T=$1
echo "const TM=$(cat timing.json)" > timing.js; node r.js s 1; python3 mix.py
N=$(python3 -c "import json;print(int(json.load(open('cues.json'))['end']*30))"); Q=$((N/4+1))
for i in 0 1 2 3; do e=$(((i+1)*Q)); [ $e -gt $N ] && e=$N; node r.js r $i $((i*Q)) $e & done; wait
for i in 0 1 2 3; do echo "file p$i.mp4"; done > l.txt
ffmpeg -y -v error -f concat -i l.txt -i mix.wav -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -ac 2 -c:a aac -b:a 192k -movflags +faststart $T.mp4
C=../council/$T; mkdir -p $C; cp subs.srt $C/script.srt
for i in 0 1 2 3; do ffmpeg -y -v error -ss $((i*20)) -t 20 -i $T.mp4 -vf "fps=2,scale=480:-1,drawtext=text='%{pts\:flt\:$((i*20))} s':x=8:y=h-26:fontsize=20:fontcolor=white:box=1:boxcolor=black,tile=5x8:padding=6" -frames:v 1 $C/sheet$i.jpg & done; wait
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -of csv $T.mp4
