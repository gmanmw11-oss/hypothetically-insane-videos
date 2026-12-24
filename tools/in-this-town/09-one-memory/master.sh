AF="highpass=f=85,equalizer=f=190:t=q:w=0.9:g=-1,equalizer=f=2200:t=q:w=0.6:g=1.5,acompressor=threshold=-22dB:ratio=1.8:attack=8:release=160:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=192000,alimiter=limit=0.8:level=false:attack=2:release=60,aresample=48000"
for v in "" _nomusic; do ffmpeg -y -loglevel error -i audio/mix$v.wav -af "$AF" -ar 48000 audio/fin$v.wav & done; wait
