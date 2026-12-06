cd /home/claude/hasavta-shelanu/tools/hashchenim_0612
export DSF=1.2
NM=/root/three3/node_modules
rm -f run.status
printf "a 0 4.3\nb 4.3 8.6\nc 8.6 12.9\nd 12.9 17.0\n" | xargs -P2 -L1 bash -c 'python3 film.py '$NM' clips/$0 $0 $1 $2 30 > l_$0.log 2>&1; echo done $0 >> run.status'
echo ALLDONE >> run.status
