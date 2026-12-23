import subprocess, json, base64, os, threading, queue
import glob
import glob
import glob
EXE=max(glob.glob(os.path.join(os.environ["LOCALAPPDATA"],"Roblox","Versions","*","StudioMCP.exe")),key=os.path.getmtime)
class C:
    def __init__(s):
        s.p=subprocess.Popen([EXE,'--stdio'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL); s.i=0; s.q=queue.Queue()
        threading.Thread(target=lambda:[s.q.put(l) for l in s.p.stdout]+[s.q.put(None)],daemon=True).start()
        s.rpc('initialize',{'protocolVersion':'2024-11-05','capabilities':{},'clientInfo':{'name':'scene','version':'1'}}); s.send({'jsonrpc':'2.0','method':'notifications/initialized'})
    def send(s,o): s.p.stdin.write((json.dumps(o)+'\n').encode()); s.p.stdin.flush()
    def rpc(s,m,p,to=40):
        s.i+=1; s.send({'jsonrpc':'2.0','id':s.i,'method':m,'params':p})
        while True:
            l=s.q.get(timeout=to)
            if l is None: raise SystemExit('mcp closed')
            r=json.loads(l)
            if r.get('id')==s.i: return r
    def call(s,n,a,to=40): return s.rpc('tools/call',{'name':n,'arguments':a},to)
if __name__=='__main__':
    c=C(); print(json.dumps(c.call('list_roblox_studios',{}))[:600])

def sid(c):
    import json,time
    for _ in range(20):
        L=[x['id'] for x in json.loads(c.call('list_roblox_studios',{})['result']['content'][0]['text'])['studios'] if x.get('mode','Unavailable')!='Unavailable']
        if L: return L[0]
        time.sleep(1)
    raise SystemExit('Studio not ready')
