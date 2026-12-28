"""python fin3.py out.mp4 : frames + mix + glow/vignette/grain + small 1-2 word captions"""
import json,re,sys,subprocess,imageio_ffmpeg
FF=imageio_ffmpeg.get_ffmpeg_exe(); J=json.load(open('shad_words.json')); T=float(sys.argv[2]) if len(sys.argv)>2 else int(J['total']*30)/30-.02; W=[x for s in J['shots'] for x in s['words']]; HOT={'shadow':'FF5AB4','own':'FF5AB4','houses':'FF5AB4','trucks':'FF5AB4','people':'FF5AB4','victor':'FF5AB4','everything':'FF5AB4','mailbox':'36C8FF','duck':'36C8FF','shortest':'36C8FF'}; nm=lambda x:re.sub(r"[^a-z']",'',x.lower())
ts=lambda x:f"0:{int(x//60):02d}:{x%60:05.2f}"
A=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding","Style: W,Arial Rounded MT Bold,76,&H00FFFFFF,&H0,&H00180C10,&H78000000,-1,0,0,0,100,100,0,0,1,6,3,5,0,0,0,1","","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
i=0
while i<len(W):
    g=[W[i]]
    if i+1<len(W) and g[0][2][-1] not in '.,!?' and len(g[0][2]+W[i+1][2])<11: g.append(W[i+1])
    i+=len(g); e=W[i][0] if i<len(W) and W[i][0]-g[-1][1]<.4 else g[-1][1]+.25
    if g[0][0]>=T: break
    t=' '.join((r'{\c&H'+HOT[nm(x[2])]+r'&}'+x[2].strip('.,')+r'{\c&HFFFFFF&}') if nm(x[2]) in HOT else x[2].strip('.,') for x in g); A.append(f"Dialogue: 0,{ts(g[0][0])},{ts(min(T,e))},W,,0,0,0,,{{\\pos(540,1500)\\fscx82\\fscy82\\t(0,80,\\fscx103\\fscy103)\\t(80,130,\\fscx100\\fscy100)}}{t}")
open('cap3.ass','w',encoding='utf-8').write('\n'.join(A))
fc="[0:v]scale=1080:1920,format=gbrp,split[a][b];[b]scale=270:480,curves=all='0/0 .8/0 1/.5',gblur=sigma=9,scale=1080:1920:flags=bicubic[g];[a][g]blend=all_mode=screen:all_opacity=.7,eq=contrast=1.05:saturation=1.28:gamma=1.16,vignette=PI/12,noise=alls=3:allf=t,scale=out_range=tv:out_color_matrix=bt709,format=yuv420p,ass=cap3.ass[v]"
subprocess.run([FF,'-v','error','-y','-framerate','30','-i','fr3/%04d.jpg','-i','../shad/mix.wav','-filter_complex',fc,'-map','[v]','-map','1:a','-af','loudnorm=I=-14.5:TP=-1.5','-ar','44100','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','18','-preset','veryfast','-c:a','aac','-b:a','192k','-t',str(T),'-movflags','+faststart',sys.argv[1]],check=True); print(sys.argv[1],T)
