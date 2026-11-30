cd /home/claude/hasavta-shelanu/tools/hashchenim_3011
export DSF=1.2
NM=/root/three3/node_modules
printf "a 0 4.5\nb 4.5 8.3\nc 8.3 11.1\nd 11.1 17.6\ne 17.6 24\n" | xargs -P2 -L1 bash -c 'python3 film.py '$NM' clips/$0 $0 $1 $2 30 > l_$0.log 2>&1; echo done $0 >> run.status'
echo ALLDONE >> run.status
