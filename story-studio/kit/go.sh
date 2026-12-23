# go.sh : from a story folder: stop, build this story's set, assemble, start
cat ../kit/pre.lua body.lua > story.lua; [ -f set.lua ] && python ../kit/build.py
python ../kit/lens.py && python ../kit/assemble.py && python stop.py && sleep 3 && { [ -f ext.lua ] && [ "$1" != keep ] && timeout 60 python run.py ext.lua; timeout 60 python playshoot.py start; }
