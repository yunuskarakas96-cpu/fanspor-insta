S=/home/claude/fanspor-insta/video/projeler/duello-uzun/klip; O=/home/claude/fanspor-insta/video/remotion/public/uzun; mkdir -p $O
k(){ # ad dosya bas sure kirp
rm -f $O/$1_*.jpg; ffmpeg -v error -y -ss $3 -t $4 -i "$S/$2" -vf "fps=30,$5scale=1920:1080:flags=lanczos:force_original_aspect_ratio=increase,crop=1920:1080,unsharp=5:5:0.6" -start_number 0 -q:v 3 $O/$1_%03d.jpg; echo "$1 $(ls $O/$1_*.jpg | wc -l)"; }
k pen08 03-ronaldo-penalti-2008.mp4 1.0 3.0 ""
k yuz08 03-ronaldo-penalti-2008.mp4 13.4 2.6 ""
k gol11 11-ronaldo-kafa-2011.mov 3.0 2.6 ""
k kosu11 11-ronaldo-kafa-2011.mov 6.3 1.7 ""
k messi11 12-messi-solo-2011.mp4 13.2 6.4 ""
k solo11 12-messi-solo-2011.mp4 0.2 7.9 ""
k gol17 21-messi-500-gol-2017.mp4 6.5 5.5 ""
k tribun 21-messi-500-gol-2017.mp4 24.6 3.4 ""
k forma17 21-messi-500-gol-2017.mp4 37.0 3.4 ""
k pen20 26-penalti-2020-a.mov 0.4 3.7 "crop=1240:698:20:12,"
k gol20 26-penalti-2020-b.mov 9.7 1.6 "crop=1150:647:65:68,"
k sakin 13b-ronaldo-calma-gol-2012.mp4 7.6 3.6 "crop=1150:647:65:70,"
k ron26 30-ronaldo-2026.mp4 0.1 5.2 ""
k ron26b 30-ronaldo-2026.mp4 9.7 2.4 ""
k rov 23-rovasata-2018.mov 15.5 2.6 "crop=1080:607:0:560,"
k rovk 23-rovasata-2018.mov 19.95 2.6 "crop=1080:607:0:420,"
