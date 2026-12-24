AF="highpass=f=125,equalizer=f=190:t=q:w=0.9:g=-6.5,equalizer=f=1900:t=q:w=0.6:g=6,acompressor=threshold=-22dB:ratio=3.5:attack=4:release=110:makeup=2.5,loudnorm=I=-14:TP=-1.5:LRA=5,aresample=192000,alimiter=limit=0.8:level=false:attack=2:release=60,aresample=48000"
for v in "" _nomusic; do ffmpeg -y -loglevel error -i audio/mix$v.wav -af "$AF" -ar 48000 audio/fin$v.wav & done; wait
