# after Gary's frames: build, preview sheet, render each story in turn; sound, captions and upload copy overlap with the next render
G=$1; shift; until grep -q RENDERED "$G"; do sleep 3; done
while [ $# -gt 0 ]; do s=$1; n=$2; shift 2
 ( cd $s; echo "== $s $(date +%T)"; bash ../kit/go.sh 2>&1 | tail -3; timeout 90 python playshoot.py all 0 60 .6 2>&1 | tail -1; cp all_0.jpg preview2.jpg; echo "PREVIEW $s"
   N=$(python -c "import json;print(int(json.load(open('words.json'))['total']*30))"); T=$(python -c "print(round($N/30-.02,2))"); rm -f fr/*.jpg pv.jpg; python playshoot.py render 0 $N && echo "RENDERED $s $(date +%T)" || echo "FAILED $s"
   ( python ../kit/finish.py $n.mp4 $T && python ../scan.py > scan.txt; bash ../kit/up.sh $n; FF=$(python -c "import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())"); E=$("$FF" -v error -i up.mp4 -f null - 2>&1 | wc -l); cp up.mp4 $n-upload.mp4; echo "READY $s errors=$E $(date +%T)" ) & 
   true )
done; wait
