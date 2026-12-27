#!/bin/bash
# Yumusak podcast tonu (27 Aralik 2026). Kullanim: ses_ton.sh girdi cikti.wav
T=$(mktemp --suffix=.wav)
ffmpeg -v error -y -i "$1" -af "highpass=f=65,equalizer=f=170:t=q:w=0.9:g=1,equalizer=f=350:t=q:w=1:g=-1,equalizer=f=3000:t=q:w=0.8:g=-2.5,highshelf=f=5500:g=-2.5:t=q:w=0.7,deesser=i=0.4:f=0.4,acompressor=threshold=-26dB:ratio=1.5:attack=30:release=300:knee=6,aresample=48000" -c:a pcm_f32le "$T"
L=$(ffmpeg -hide_banner -i "$T" -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print $2}')
ffmpeg -v error -y -i "$T" -af "volume=$(python3 -c "print(-16-($L))")dB,alimiter=limit=0.8:attack=8:release=120:level=0" -c:a pcm_s24le "$2"; rm "$T"
