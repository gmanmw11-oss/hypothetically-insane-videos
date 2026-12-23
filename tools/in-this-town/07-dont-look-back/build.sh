# build.sh <name>: render 4 parts, mux both copies, check, make council sheets
mkdir -p out; for i in 0 1 2 3; do node render.cjs video $i 4 > r$i.log 2>&1 & done; wait; grep -hE "ERR|done" r?.log
for v in ":" "_nomusic:-no-music"; do ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i audio/fin${v%%:*}.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out/$1${v##*:}.mp4 & done; wait
for f in out/$1*.mp4; do ls -la $f; ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,nb_frames,duration -of csv $f; ffmpeg -hide_banner -i $f -af ebur128=peak=true -vn -f null - 2>&1 | grep -E " I:|Peak:" | tail -2; done
bash ../council/prep.sh . out/$1.mp4 ../council/$2; echo sheets ready
