python3 voice_run.py | grep -E "^line|^total"; python3 pitch.py .
python3 events.py; python3 mix.py nomusic|tail -1; python3 score.py; bash master.sh; python3 chk.py
for f in fin fin_nomusic; do ffmpeg -hide_banner -i audio/$f.wav -af ebur128=peak=true -vn -f null - 2>&1 | grep -E " I:|Peak:" | tail -2; done
echo END
