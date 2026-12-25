ex(){ mkdir -p web/c/$1; rm -f web/c/$1/*; ffmpeg -v error -y -ss $3 -i src/$2.mp4 -t $4 -vf "setpts=$5*PTS,fps=30,crop=$6,scale=$7:flags=lanczos,eq=contrast=1.08:saturation=1.12" -q:v 3 web/c/$1/%03d.jpg; echo $1 $(ls web/c/$1 | wc -l); }
ex bean 12000309 1 6 1 "ih*0.62:ih:(iw-ih*.62)*.32:0" 1080:-2
ex pour 4458591 1 8 1 "ih*0.62:ih:iw*.18:0" 1080:-2
ex mold 4458588 2 9 1 "ih*1.45:ih:iw*.18:0" 1000:-2
ex robo 855117 0 5.4 1 "ih*1.45:ih:(iw-ih*1.45)*.4:0" 1000:-2
ex candy 8670879 1.5 6 1 "ih*1.45:ih:(iw-ih*1.45)*.3:0" 1000:-2
ex knife 5152004 2 8 1 "ih*0.62:ih:iw*.5:0" 1080:-2
