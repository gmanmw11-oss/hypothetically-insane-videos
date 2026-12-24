# tune.sh <silence inside lines> <gap between lines>
cp audio_raw2/l*.wav audio_raw2/lines.json audio/
sed -i -E "s/x\[\"words\"\],[0-9.]+\)/x[\"words\"],$1)/;s/KEEP.get\(i,[0-9.]+\)/KEEP.get(i,$2)/;s/KEEP=\{.*\}  /KEEP={11:.2,12:.26,15:.34,18:.36,24:.03}  /" retime.py
python3 retime.py | tail -1; python3 ../ref2/cmp.py timing.json | tail -1
