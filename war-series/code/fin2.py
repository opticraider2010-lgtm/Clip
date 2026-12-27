"""python ../day2/fin2.py out.mp4 : frames + mix.wav + captions + top signs (cues.json hud: [words, text, offset])"""
import json,re,sys,os,subprocess,imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); J=json.load(open('words.json')); T=int(J['total']*30)/30-.02; W=[x for s in J['shots'] for x in s['words']]; nm=lambda x:re.sub(r"[^a-z0-9']",'',x.lower()); C=json.load(open('cues.json')); HOT=set(nm(x) for x in C['hot']); WL=[nm(x[2]) for x in W]
def at(q): q=q.split(); return W[next(i for i in range(len(W)) if WL[i:i+len(q)]==q)][0]
ts=lambda x:f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
A=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding","Style: W,Arial Rounded MT Bold,96,&H00FFFFFF,&H0,&H00141014,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,5,0,0,0,1","","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
i=0
while i<len(W):
    g=[W[i]]
    while len(g)<3 and i+len(g)<len(W) and g[-1][2][-1] not in '.,!?' and len(' '.join(x[2] for x in g))+len(W[i+len(g)][2])<15: g.append(W[i+len(g)])
    i+=len(g); e=W[i][0] if i<len(W) and W[i][0]-g[-1][1]<.4 else g[-1][1]+.25
    txt=' '.join((r'{\c&H3030FF&}'+x[2].strip('.,')+r'{\c&HFFFFFF&}') if nm(x[2]) in HOT else x[2].strip('.,') for x in g)
    A.append(f"Dialogue: 0,{ts(g[0][0])},{ts(min(T,e))},W,,0,0,0,,{{\\pos(540,1330)\\fscx78\\fscy78\\t(0,90,\\fscx104\\fscy104)\\t(90,150,\\fscx100\\fscy100)}}{txt}")
H=[(at(h[0])+(h[2] if len(h)>2 else -.05),h[1]) for h in C['hud']]
for (a,x),(b,_) in zip(H,H[1:]+[(T,'')]):
    assert b>a,(a,b,x)
    if x.strip(): A.append(f"Dialogue: 1,{ts(max(0,a))},{ts(b)},W,,0,0,0,,{{\\pos(540,300)\\fs84\\bord8\\fscx70\\fscy70\\t(0,80,\\fscx108\\fscy108)\\t(80,150,\\fscx100\\fscy100)}}{x}")
open('cap.ass','w',encoding='utf-8').write('\n'.join(A)); black=C.get('black'); vf='scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,ass=cap.ass'+(f",fade=t=out:st={T-black:.2f}:d=0.06" if black else '')
subprocess.run([FF,'-v','error','-y','-framerate','30','-i','fr/%04d.jpg','-i','mix.wav','-vf',vf,'-af','loudnorm=I=-14.5:TP=-1.5','-ar','44100','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(T),'-movflags','+faststart',sys.argv[1]],check=True)
print(sys.argv[1],round(os.path.getsize(sys.argv[1])/1e6,1),'MB',round(T,1),'s')
