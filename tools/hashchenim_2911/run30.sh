cd /home/claude/hasavta-shelanu/tools/hashchenim_2911
export DSF=1.2 NM=/root/three3/node_modules
T0=0 python3 film.py $NM clips/a a 4.3 30 > la.log 2>&1 &
T0=3.6 python3 film.py $NM clips/b b 3.3 30 > lb.log 2>&1 &
T0=6.2 python3 film.py $NM clips/c c 3.8 30 > lc.log 2>&1 &
wait
T0=9.3 python3 film.py $NM clips/d d 7.2 30 > ld.log 2>&1 &
T0=15.8 python3 film.py $NM clips/e e 7.1 30 > le.log 2>&1 &
wait
cd ..; THREE3=/root/three3 python3 reels_kit/compose.py hashchenim_2911/reel.json hashchenim_2911/frames > hashchenim_2911/compose.log 2>&1
echo ALLDONE >> hashchenim_2911/compose.log
