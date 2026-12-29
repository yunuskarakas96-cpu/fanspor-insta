set -e; K=$1; P=$2; cd /home/claude/fanspor-insta/video/remotion
ffmpeg -v error -y -i /home/claude/w/${K}_goruntu.mp4 -i public/$K/miks.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 18 -maxrate 22M -bufsize 30M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart ../projeler/$P/video.mp4
ls -la ../projeler/$P/video.mp4; ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -of csv=p=0 ../projeler/$P/video.mp4
ffmpeg -hide_banner -i ../projeler/$P/video.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | grep -E ' I:|Peak:' | tail -2
ffmpeg -v error -y -i ../projeler/$P/video.mp4 -vf "fps=1.25,scale=216:-2,tile=10x4" -frames:v 1 /tmp/$K.jpg
ffmpeg -hide_banner -i ../projeler/$P/video.mp4 -vf blackdetect=d=0.05:pix_th=0.04 -an -f null - 2>&1 | grep black_start || true
