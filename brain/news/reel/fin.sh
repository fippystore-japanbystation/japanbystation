# fin.sh letter name time
cd /home/claude/cut; N=reel-2026-12-31-$3-$2.mp4; bash slim2.sh out/$1-final.mp4 out/$N; bash /tmp/pub.sh ${EXTRA} /home/claude/cut/out/$N; sleep 8
C=$(curl -s -o /dev/null -w "%{http_code}" https://raw.githubusercontent.com/fippystore-japanbystation/japanbystation/news-media/$N); echo raw $C; [ $C = 200 ] || exit 1
cd /home/claude/jbs-news; git pull -q --rebase --autostash; T=$3; python3 /tmp/q.py "2026-12-31-$3-$2|$1.txt|$N|2026-12-31T${T:0:2}:${T:2:2}:00+08:00"; git add --sparse brain/news; git commit -qm "news: queue 31 Dec $3 [CF-Pages-Skip]"; git push -q origin studio; git status -sb | head -1; date
