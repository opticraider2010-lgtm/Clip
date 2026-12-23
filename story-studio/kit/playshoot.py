"""python playshoot.py start | stills t t t | render a b"""
import sys,json,time,os
from PIL import Image
from mcp import C,sid
from grab import studio,Grab
c=C()
SID=sid(c)
def lua(code,dm='Client'):
    r=c.call('execute_luau',{'studio_id':SID,'datamodel_type':dm,'code':code},50)['result']
    if r.get('isError'): print('LUA',r['content'][0]['text'][:900]); sys.exit(1)
    return r['content'][0]['text']
def play(on): r=c.call('start_stop_play',{'studio_id':SID,'is_start':on},60)['result']; print(r['content'][0]['text'][:200])
mode=sys.argv[1]
if mode=='start':
    st=c.call('get_studio_state',{'studio_id':SID})['result']['content'][0]['text']
    if 'Client' in st: play(False); time.sleep(2)
    src=open('scene.lua',encoding='utf-8').read()
    print(lua('local F=workspace.Vid for _,x in F:GetChildren() do if x.Name:match("^face_") or x.Name:match("^tag_") or x.Name=="Scene" then x:Destroy() end end for _,m in F:GetChildren() do if m:FindFirstChild("Humanoid") then m:ScaleTo(1) end end local m=Instance.new("ModuleScript") m.Name="Scene" m.Source=[==['+src+']==] m.Parent=F game.Players.CharacterAutoLoads=false local f,err=loadstring(m.Source) if not f then return "SYNTAX "..tostring(err) end local ok,e=pcall(function() workspace.StreamingEnabled=false end) return tostring(ok)..tostring(e)..tostring(workspace.StreamingEnabled)','Edit'))
    play(True); time.sleep(5)
    print(lua('for _,x in Enum.CoreGuiType:GetEnumItems() do pcall(function() game.StarterGui:SetCoreGuiEnabled(x,false) end) end pcall(function() game.StarterGui:SetCore("TopbarEnabled",false) end) local pg=game.Players.LocalPlayer:FindFirstChild("PlayerGui") if pg then for _,g in pg:GetChildren() do if g:IsA("ScreenGui") then g.Enabled=false end end end require(workspace.Vid.Scene).frame(1) local R=game:GetService("RunService") pcall(function() R:UnbindFromRenderStep("VidCam") end) R:BindToRenderStep("VidCam",3000,function() local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Scriptable c.CFrame=_G.cf end) task.wait(.3) return tostring(workspace.CurrentCamera.CFrame.UpVector).." "..tostring(workspace.CurrentCamera.ViewportSize)'))
G=Grab([x for x in studio() if ' - Roblox Studio' in x[1]][0][0])
def frame(t):
    lua(f'require(workspace.Vid.Scene).frame({t:.4f}) game:GetService("RunService").RenderStepped:Wait() game:GetService("RunService").RenderStepped:Wait() return 1'); time.sleep(.03); return Image.fromarray(G())
if mode=='start': frame(1.0).save('win.png')
BOX=None
if os.path.exists('box.json'): BOX=json.load(open('box.json'))
def cut(i): return i.crop(BOX).transpose(Image.Transpose.ROTATE_90)
if mode=='stills':
    ts=[float(x) for x in sys.argv[2:]]; frame(ts[0]); t0=time.time(); ims=[cut(frame(t)) for t in ts]; print('per frame',(time.time()-t0)/len(ts),ims[0].size)
    W=300;H=round(W*ims[0].height/ims[0].width);n=6;s=Image.new('RGB',(W*n,H*((len(ims)+n-1)//n)))
    for k,i in enumerate(ims): s.paste(i.resize((W,H)),(k%n*W,k//n*H)); i.save(f'still_{k}.jpg',quality=95)
    s.save('sheet.jpg',quality=88)
if mode=='render':
    a,b=int(sys.argv[2]),int(sys.argv[3]); os.makedirs('fr',exist_ok=True); frame(a/30); time.sleep(2.5)
    import bisect; cuts=json.loads(lua('return game:GetService("HttpService"):JSONEncode(require(workspace.Vid.Scene).cuts)')); last=None
    for k in range(a,b):
        c0=bisect.bisect(cuts,k/30)
        if c0!=last: frame(k/30); time.sleep(1.6); last=c0   # lamps need time to load after a cut
        cut(frame(k/30)).save(f'fr/{k:04d}.jpg',quality=94)
    print('done',a,b)

if mode=='all':
    cuts=json.loads(lua('return game:GetService("HttpService"):JSONEncode(require(workspace.Vid.Scene).cuts)')); T=json.load(open('words.json'))['total']; n0,n1=int(sys.argv[2]),int(sys.argv[3]); f=float(sys.argv[4]) if len(sys.argv)>4 else .6
    ims=[]; e=cuts[1:]+[T]
    for k in range(n0,min(n1,len(cuts))): frame(cuts[k]+(e[k]-cuts[k])*f); time.sleep(.35); ims.append((k,cut(frame(cuts[k]+(e[k]-cuts[k])*f))))
    W=225;H=400;n=8;s=Image.new('RGB',(W*n,H*((len(ims)+n-1)//n)))
    for j,(k,i) in enumerate(ims): s.paste(i.resize((W,H)),(j%n*W,j//n*H))
    s.save(f'all_{n0}.jpg',quality=88); print(len(cuts),'shots')
