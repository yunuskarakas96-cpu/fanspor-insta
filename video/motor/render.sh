#!/bin/sh
# paralel render: 8 parça, sonra birleştir
cd /root/mc
N=$(/opt/venv/bin/python -c "import math;print(int(36.6*30))")
P=8; S=$(( (N + P - 1) / P ))
rm -f /tmp/part_*.mp4 /tmp/parts.txt
for i in $(seq 0 $((P-1))); do
  a=$((i*S)); b=$(((i+1)*S))
  /opt/venv/bin/python comp.py render /tmp/part_$i.mp4 $a $b > /tmp/r_$i.log 2>&1 &
  echo "file '/tmp/part_$i.mp4'" >> /tmp/parts.txt
done
wait
ffmpeg -v error -y -f concat -safe 0 -i /tmp/parts.txt -c:v libx264 -preset slow -b:v 15M -maxrate 20M -bufsize 30M -pix_fmt yuv420p -movflags +faststart /ComfyUI/output/mcout/silent.mp4
echo "ALL RENDERED"
