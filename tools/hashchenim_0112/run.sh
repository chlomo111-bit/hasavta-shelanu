cd /home/claude/hasavta-shelanu/tools/hashchenim_0112
export DSF=1.2
NM=/root/three3/node_modules
rm -f run.status
printf "a 0 4.4\nb 4.4 7.0\nc 7.0 13.0\nd 13.0 17.9\n" | xargs -P2 -L1 bash -c 'python3 film.py '$NM' clips/$0 $0 $1 $2 30 > l_$0.log 2>&1; echo done $0 >> run.status'
echo ALLDONE >> run.status
