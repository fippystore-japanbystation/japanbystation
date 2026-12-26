ex(){ mkdir -p web/c/$1; rm -f web/c/$1/*; ffmpeg -v error -y -ss $3 -i src/$2.mp4 -t $4 -vf "fps=30,crop=$5,scale=1080:1920:flags=lanczos,eq=contrast=1.08:saturation=1.15" -q:v 3 web/c/$1/%03d.jpg; echo $1 $(ls web/c/$1 | wc -l); }
ex server 1085656 0 6 "ih*0.5625:ih:iw*.42:0"
ex disco 8114934 0 6 "iw:ih:0:0"
ex ring 6657898 2 6 "iw:ih:0:0"
ex code 854053 0 6 "ih*0.5625:ih:iw*.5:0"
ex conf 5715565 0 6 "iw:ih:0:0"
ex lap 5483085 0 6 "ih*0.5625:ih:iw*.3:0"
