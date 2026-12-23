# up.sh name : small upload copy (under 10 MB) + contact sheet + copy to Downloads
T=$(python -c "import json;print(json.load(open('words.json'))['total'])"); FF=$(python -c "import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())"); BR=$(python -c "print(int(9.2e6*8/$T/1000-134))")
"$FF" -v error -y -i $1.mp4 -c:v libx265 -preset fast -b:v ${BR}k -x265-params "vbv-maxrate=2600:vbv-bufsize=5000:log-level=error:pools=4" -tag:v hvc1 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart up.mp4; S=$(stat -c %s up.mp4); echo "upload copy $S bytes"
"$FF" -v error -y -i up.mp4 -vf "fps=48/$T,scale=200:-1,tile=8x6" -frames:v 1 pv.jpg; [ $S -gt 1000000 ] && [ $S -lt 10000000 ] && cp $1.mp4 "$HOME/Downloads/" && rm -f fr/*.jpg; echo DONE $1
