cd /home/claude/hasavta-shelanu/tools/hashchenim_0212
export DSF=1.2
NM=/root/three3/node_modules
rm -f run.status
printf "a 0 5.1\nb 5.1 9.8\nc 9.8 14.2\nd 14.2 16.5\n" | xargs -P3 -L1 bash -c 'python3 film.py '$NM' clips/$0 $0 $1 $2 30 > l_$0.log 2>&1; echo done $0 >> run.status'
echo ALLDONE >> run.status
