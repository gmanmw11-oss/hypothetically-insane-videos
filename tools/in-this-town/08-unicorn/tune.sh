cp audio_raw2/l*.wav audio_raw2/lines.json audio/
python3 retime.py | tail -1; python3 ../ref2/cmp.py timing.json | tail -1
