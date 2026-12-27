r=$1; cd /home/claude/cut; rm -f st/$r[0-9]*.jpg; (cd web; RR=$r node film.mjs stills "$(cd ..; python3 pts.py $r)" $r); python3 sheet.py $r 9 215 /tmp/s_$r.jpg
