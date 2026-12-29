cd /home/claude/cut
for r in z o x y; do
 n=$(python3 -c "from scripts import R;print(len(R['$r']))")
 while [ $(ls wav2 | grep -c "^$r[01]") -lt $n ]; do sleep 5; done; sleep 6
 python3 check_voice.py wav2/$r[01]*.wav 2>/dev/null | grep '>>' > v_$r.txt
 python3 align.py $r > al_$r.txt 2>/dev/null; python3 audio.py $r >> al_$r.txt 2>&1; echo $r aligned >> auto30.log
done; echo ALLDONE > auto30.done
