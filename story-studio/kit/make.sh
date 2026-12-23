# make.sh name : render everything, add sound and captions, check, make an upload copy under 10 MB
N=$(python -c "import json;print(int(json.load(open('words.json'))['total']*30))"); T=$(python -c "print(round($N/30-.02,2))"); FF=$(python -c "import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())")
rm -f fr/*.jpg; python playshoot.py render 0 $N && echo RENDERED && python ../kit/finish.py $1.mp4 $T && python ../scan.py > scan.txt; tail -3 scan.txt
bash ../kit/up.sh $1
