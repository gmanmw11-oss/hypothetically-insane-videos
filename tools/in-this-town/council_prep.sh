# prep.sh <workdir> <mp4> <outdir>
mkdir -p $3; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $2)
ffmpeg -y -loglevel error -t 6 -i $2 -vf "fps=2,scale=300:-1,tile=6x2" -frames:v 1 $3/hook.jpg &
ffmpeg -y -loglevel error -sseof -2 -i $2 -vf "fps=4,scale=300:-1,tile=4x2" -frames:v 1 $3/end.jpg &
for i in 0 1 2 3; do ffmpeg -y -loglevel error -ss $((i*15)) -t 15 -i $2 -vf "fps=1,scale=300:-1,tile=5x3" -frames:v 1 $3/part$i.jpg & done; wait
python3 -c "
import json;d=json.load(open('$1/timing.json'))
open('$3/script.txt','w').write('\n'.join(f\"{l['s']:5.1f}s {l['who']}: {l['text']}\" for l in d['lines'])+f\"\nEND {d['total']:.1f}s\")"
