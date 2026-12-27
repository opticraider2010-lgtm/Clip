"""film.py a b : render frames a..b, resuming if Studio drops; every frame must be newer than this start"""
import subprocess,sys,os,time
a,b=int(sys.argv[1]),int(sys.argv[2]); t0=time.time(); os.makedirs('fr',exist_ok=True)
new=lambda i:os.path.exists('fr/%04d.jpg'%i) and os.path.getmtime('fr/%04d.jpg'%i)>=t0-1
for tr in range(8):
    while a<b and new(a): a+=1
    if a>=b: break
    a=max(int(sys.argv[1]),a-2); print('from',a,flush=True)
    for q in range(20):
        r=subprocess.run([sys.executable,'run.py','../ql.lua','Client'],capture_output=True,text=True,timeout=40)
        if 'Level21' in r.stdout: break
        time.sleep(3)
    r=subprocess.run([sys.executable,'playshoot.py','render',str(a),str(b)],capture_output=True,text=True,timeout=900); print((r.stdout+r.stderr)[-250:],flush=True)
m=[i for i in range(int(sys.argv[1]),b) if not new(i)]; print('missing',m[:5],len(m)); sys.exit(bool(m))
