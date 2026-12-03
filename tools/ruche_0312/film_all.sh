#!/bin/bash
# filme tout le reel en un plan (10 i/s)
cd /home/claude/hasavta-shelanu/tools/ruche_0312
AMP=$(python3 -c "import json;print(json.dumps({'amp':json.load(open('amp.json'))}))")
SHX="$AMP" DSF=1.5 FPS=10 python3 film.py /root/ruche0312_frames all 16.7
