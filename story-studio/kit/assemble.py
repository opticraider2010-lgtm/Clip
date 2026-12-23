"""engine (faces, poses, lights) + story.lua (shots) + tail -> scene.lua. Motion upgrades live here, shared by every story."""
import json,re
s=open('engine_src.lua',encoding='utf-8').read(); i=s.index('local shots={}'); j=s.index('M.cuts={}'); eng,tail=s[:i],s[j:]
J=json.load(open('words.json')); w=[x for q in J['shots'] for x in q['words']]
norm=lambda x:re.sub(r"[^a-z0-9']",'',x.lower())
a=eng.index('local W={["hook"]'); b=eng.index('\n',eng.index('local TOTAL='))
eng=eng[:a]+'local WL={'+','.join('{%.3f,%.3f,"%s"}'%(x[0],x[1],norm(x[2])) for x in w)+'}\nlocal TOTAL=%.3f'%J['total']+eng[b:]
def R(x,y):
    global eng
    assert eng.count(x)==1,(eng.count(x),x[:70]); eng=eng.replace(x,y)
# faces: more expressions, each mood drifts between variants, brows keep moving, mouths can show teeth
R('local NOW=0','local NOW=0 local SH0,SHK=0,0 local FK="smile" local MV={}')
R(' worry={eye=.19',''' joy={eye=.17,arc=true,brow=-6,by=.19,mouth="laugh"}, beam={eye=.18,brow=-8,by=.18,mouth="ee"}, warm={eye=.17,arc=true,brow=-4,by=.21,mouth="line"}, smirk={eye=.13,brow=5,by=.23,mouth="skew"},
 gasp={eye=.25,brow=-13,by=.1,mouth="o",pupil=.4}, nerv={eye=.2,brow=-17,by=.17,mouth="ee"}, sigh={eye=.1,brow=-20,by=.24,mouth="frown"}, side={eye=.12,brow=5,by=.27,mouth="skew"}, glare={eye=.11,brow=18,by=.26,mouth="frown"}, strain={eye=.1,brow=18,by=.27,mouth="ee"}, sob={eye=.02,brow=-24,by=.22,mouth="big"}, talkw={eye=.18,brow=-3,by=.2,mouth="wide"}, talke={eye=.16,brow=2,by=.215,mouth="ee"},
 worry={eye=.19''')
R('local function face(m,kind,s,gl)\n','''local VAR={happy={"happy","beam","joy"},smile={"smile","warm","smile","smirk"},shock={"shock","gasp"},worry={"worry","nerv"},sad={"sad","sigh"},bored={"bored","side"},stern={"stern","glare"},grit={"grit","strain"},cry={"cry","sob"}}
local function face(m,kind,s,gl) local vv=VAR[kind] if vv then kind=vv[1+math.floor((NOW-SH0+(#m.Name*.23)%.6)/.95)%#vv] end local bq=math.floor(sin(NOW*2.1+#m.Name)*1.49+.5)
''')
R('..lid..gz[1]..gz[2]','..lid..gz[1]..gz[2]..bq')
R('  if e.eye<.05 or lid==1 then box','  if e.arc then box(g,x-.04,.445,.1,.03,INK,.5,-34,2) box(g,x+.04,.445,.1,.03,INK,.5,34,2) elseif e.eye<.05 or lid==1 then box')
R('box(g,x+sd*.005,e.by-.005+','box(g,x+sd*.005,e.by-.005-bq*.014+')
R('-sd*(e.brow+(Q.btilt or 0))','-sd*(e.brow-bq*3+(Q.btilt or 0))')
R(' if mo=="flat" then',' if mo=="skew" then box(g,.54,my,.2*mw,.034,INK,.5,-13) elseif mo=="flat" then')
R('big={.24,.25}})','big={.24,.25},wide={.27,.12},ee={.29,.095},laugh={.34,.21}})')
R('mo=="grin" and .35 or .5)','(mo=="grin" or mo=="laugh" or mo=="ee") and .35 or .5)')
R('if mo~="small" then','if mo=="ee" then box(b,.5,.5,.92,.8,WHITE,.3,0,2) box(b,.5,.5,.92,.09,Color3.fromRGB(190,180,184),0,0,3) elseif mo~="small" then')
R('if mo=="grin" or mo=="big" then','if mo=="grin" or mo=="big" or mo=="laugh" or mo=="wide" then')
# pose: steps come from real ground speed so feet do not slide; body drops as legs open so feet touch; passing foot lifts
R(' local sw=sin(ph)*rad(42)*amp local bob=math.abs(cos(ph))*.12*amp*s',''' local sd=#m.Name*1.3+(m.Name:byte(2) or 0)*.37 local pre={} for k,v in o do pre[k]=v end o=pre
 local mv=MV[m.Name] local sp,wp,dir=0,mv and mv.ph or sd,1 local dt=mv and NOW-mv.t or 9
 if dt==0 then sp=mv.sp dir=mv.dir elseif math.abs(dt)<.06 then local d=(pos-mv.p)*V(1,0,1)/dt sp=d.Magnitude if sp>45 then sp=0 end if d:Dot((A(0,rad(yaw),0)*CF(0,0,-1)).Position)<-.35*sp then dir=-1 end end
 local ground=math.abs(pos.Y-300)<.3 and not o.rl and not o.ll and not o.still local v=sp/s local ang=rad(lerp(24,50,math.clamp(v/14,0,1)))
 if ground and v>.5 then amp=math.clamp(v/4,.3,1) if dt>0 and dt<.06 then wp+=dir*2*pi*sp*dt/(8*s*sin(ang)*amp) end ph=wp elseif ground then amp=amp*.25 ang=rad(30) else ang=rad(42) end
 MV[m.Name]={t=NOW,p=pos,ph=wp,sp=sp,dir=dir} local run=ground and math.clamp((v-7)/8,0,1) or 0
 local idle=o.still and 0 or 1-amp local br=sin(NOW*2.3+sd)*idle local ws=sin(NOW*.9+sd)*idle local e0=math.exp(-6*math.max(0,NOW-SH0))
 o.lean=(o.lean or 0)-(5+11*run)*amp+.8*br o.tilt=(o.tilt or 0)+2.2*sin(ph)*amp+.9*ws o.nod=(o.nod or 0)+1.6*br+3*amp*math.abs(cos(ph)) o.look=(o.look or 0)+3*ws-6*sin(ph)*amp
 if idle>.5 then local g=0
  if FK:sub(1,4)=="talk" or FK=="sadtalk" then g=.17*sin(NOW*4.3+sd)+.09*sin(NOW*7.7) o.nod+=3.5*sin(NOW*5.9+sd) o.tilt+=1.5*sin(NOW*2.9)
  elseif FK=="happy" then g=.1*sin(NOW*6+sd) if ground then o.up=(o.up or 0)+.1*s*math.abs(sin(NOW*5.2+sd)) end
  elseif FK=="shock" then o.lean-=-9*e0 g=.35*e0 elseif FK=="worry" or FK=="cry" then o.look+=1.6*sin(NOW*17) elseif FK=="sad" then o.nod-=5 end
  if o.ra then o.ra+=.035*br+g else o.ra=.05*br+math.abs(g) end if o.la then o.la-=.035*br+g*.8 else o.la=-.05*br-math.abs(g)*.8 end end
 local sw=sin(ph)*ang*amp local bob=ground and -2*s*(1-cos(sw)) or math.abs(cos(ph))*.17*amp*s local liftR,liftL=math.max(0,-cos(ph))*.26*amp*s,math.max(0,cos(ph))*.26*amp*s if not ground then liftR,liftL=0,0 end''')
R('["Right Shoulder"]=A(0,0,o.ra or sw)','["Right Shoulder"]=A(0,0,o.ra or sw*(.85+.35*run))') ; R('["Left Shoulder"]=A(0,0,o.la or sw)','["Left Shoulder"]=A(0,0,o.la or sw*(.85+.35*run))')
R('["RootJoint"]=CFrame.identity}','["RootJoint"]=A(0,0,rad(7)*sin(ph)*amp)}')
R('jt.C0=(r-r.Position*(1-s))*x','jt.C0=CF(0,n=="Right Hip" and liftR or n=="Left Hip" and liftL or 0,0)*(r-r.Position*(1-s))*x')
R(' pose(m,p,yaw,s,ph or 0,amp or 0,o) face(',' FK=f or "smile" pose(m,p,yaw,s,ph or 0,amp or 0,o) face(')
# camera: quick settle at each cut plus a slow hand-held drift; SHK adds impact shake
R('local function camera(p,l,fov) ','''local LIFE local LP,LC={},{} local DOF=game.Lighting:FindFirstChild("VidDepthOfFieldEffect")
-- background life: people walk, birds flap, dust floats, flags sway. Anything in the set with an "mv" attribute moves by the clock
local function life(p) local t=NOW if not LIFE then LIFE={} for _,m in workspace.Set:GetDescendants() do local k=m:IsA("Model") and m:GetAttribute("mv") if k then local e={k=k,a=m:GetAttribute("a"),b=m:GetAttribute("b"),base=m:GetAttribute("base"),P={}} local pv=m:GetPivot() local i=1 while m:FindFirstChild("p"..i) do local x=m["p"..i] e.P[i]={x,pv:ToObjectSpace(x.CFrame)} i+=1 end LIFE[#LIFE+1]=e end end end
 table.clear(LP) table.clear(LC) for _,e in LIFE do if (e.base.Position-p).Magnitude<170 then local a,b=e.a,e.b local c=e.base local k=e.k local w=0
  if k=="walk" then w=sin(t*a*2.3+b) c=c*CF(0,.07*math.abs(cos(t*a*2.3+b)),-(((t*a+b*7.3)%36)-18))*A(0,.05*w,0) elseif k=="bird" then local q=t*.22*(1+a*.08)+b c=CF(c.Position+V(sin(q)*34,sin(t*.8+b)*2,cos(q)*22))*A(0,q-pi/2,.25) w=sin(t*9+b*2) elseif k=="dust" then c=c*CF(sin(t*.5*a+b)*1.4,(t*a*.5+b)%3-1.5+sin(t*.7+b)*.3,cos(t*.4*a+b*2)*1.2) elseif k=="sway" then c=c*A(0,sin(t*2.6+b)*a,sin(t*1.7+b)*a*.4) end
  for i,x in e.P do local o=x[2] if k=="walk" then if i==2 or i==14 then o=CF(0,1.6,0)*A(.6*w,0,0)*CF(0,-1.6,0)*o elseif i==3 or i==15 then o=CF(0,1.6,0)*A(-.6*w,0,0)*CF(0,-1.6,0)*o elseif i==4 or i==6 then o=CF(0,3,0)*A(-.55*w,0,0)*CF(0,-3,0)*o elseif i==5 or i==7 then o=CF(0,3,0)*A(.55*w,0,0)*CF(0,-3,0)*o end elseif k=="bird" and (i==2 or i==3) then o=A(0,0,(i==2 and -1 or 1)*.75*w)*o end LP[#LP+1]=x[1] LC[#LC+1]=c*o end end end if #LP>0 then workspace:BulkMoveTo(LP,LC,Enum.BulkMoveMode.FireCFrameChanged) end end
local function camera(p,l,fov) life(p) if DOF then local d=(p-l).Magnitude DOF.FocusDistance=d DOF.InFocusRadius=math.max(12,d*.9) DOF.FarIntensity=d<14 and .3 or .12 end local q=NOW-SH0 local e=math.exp(-q*9) local d=(p-l).Magnitude fov=fov*(1+.07*e) p=p+V(sin(NOW*1.1)*.0045+sin(NOW*2.7)*.0018,sin(NOW*1.45+1)*.004,0)*d+V(sin(NOW*71),cos(NOW*83),0)*SHK*.05*d SHK=0 ''')
eng+='''
local C0=1 local function norm(x) return (x:lower():gsub("[^a-z0-9']","")) end
-- at("two words"): time those words are next spoken after the previous match
local function at(q) local T={} for x in q:gmatch("%S+") do T[#T+1]=norm(x) end for i=C0,#WL-#T+1 do local ok=true for j=1,#T do if WL[i+j-1][3]~=T[j] then ok=false break end end if ok then C0=i+1 return WL[i][1] end end error("not in script: "..q) end
local function pop(k,a,b) return backout(math.clamp((k-a)/(b-a),0,1)) end
'''
tail=tail.replace(' shots[i][2](t,t-a',' SH0=a if i~=M.li or math.abs(t-(M.lt or -9))>.06 then local h=t+1/30 NOW=h shots[i][2](h,h-a,math.clamp((h-a)/(b-a),0,1)) NOW=t end M.li,M.lt=i,t shots[i][2](t,t-a')
open('scene.lua','w',encoding='utf-8').write(eng+open('story.lua',encoding='utf-8').read()+'\n'+tail)
