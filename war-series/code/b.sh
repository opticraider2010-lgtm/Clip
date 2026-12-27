# bash ../day4/b.sh o|v|b
H=""; [ $1 != o ] && H=../day4/headw.lua
cat ../day4/head4.lua $H ../day4/body_$1.lua > body.lua; cat ../kit/pre.lua body.lua > story.lua; python ../kit/assemble.py && python ../kit/up3.py && (python stop.py >/dev/null 2>&1; python playshoot.py start | tail -n 1)
