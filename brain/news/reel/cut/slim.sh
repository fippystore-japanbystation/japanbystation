# slim.sh in out : keep under ~65 MB so Facebook can fetch it
ffmpeg -v error -y -i $1 -map 0 -c:v libx264 -preset medium -crf 22 -maxrate 6500k -bufsize 13M -g 60 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart $2.tmp.mp4 && mv $2.tmp.mp4 $2; ls -la $2
