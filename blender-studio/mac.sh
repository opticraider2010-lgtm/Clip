#!/bin/bash
# bash mac.sh setup | check | stills 1.5 5.5 ... | render [name] | sound | finish out.mp4     (run from blender-studio/)
# The project is shad ("The Biggest Shadow"): bl/sw.py is the scene, bl/fin5.py the finish.
set -e; cd "$(dirname "$0")"; B="${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}"; [ -d .venv ] && source .venv/bin/activate; export OUT="$PWD/bl"; F="${FOLDER:-fr3}"
bl(){ (cd bl && "$B" -b --factory-startup -P sw.py -- "$@" 2>&1 | grep -E "CHECK|STILL|SHOTS|^F |Error|line"); }
case "$1" in
 setup) python3 -m venv .venv; source .venv/bin/activate; pip install -q --upgrade pip; pip install -q numpy scipy pillow onnxruntime tokenizers imageio-ffmpeg faster-whisper yt-dlp
        FF=$(python -c "import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())"); "$FF" -v error -filters 2>/dev/null | grep -q " ass " && echo "captions OK" || echo "This ffmpeg cannot burn captions. Install one that has libass and set IMAGEIO_FFMPEG_EXE to its path."
        "$B" --version | head -1 ;;
 check)  bl check ;;
 stills) shift; mkdir -p bl/st; rm -f bl/st/*.jpg; PCT=40 SPP=12 bl still "$@"; (cd bl && python sh.py); echo "look at bl/sheet.jpg" ;;
 render) N=$(python -c "import json;print(int(json.load(open('bl/shad_words.json'))['total']*30))"); PCT=100 SPP=20 bl anim 0 "$N" "$F" ;;
 sound)  (cd shad && python ../day3/snd3.py) ;;
 finish) (cd bl && python fin5.py "$2") ;;
 *) sed -n 2,3p "$0" ;;
esac
