local T0=V(2300,300,0) FS.MiloH=FS.Milo IRIS.MiloH=IRIS.Milo FS.GrandpaH=FS.Grandpa IRIS.GrandpaH=IRIS.Grandpa SC.Granny=.78 SC.Mom=.92
FS.Granny={w=.17,h=.9,r=.5,sp=.17,slant=-3,iris=.6,lash=true,brow=RGB(220,220,226),bw=.16,bh=.035,lines=true,blush=RGB(240,140,130),mw=.8} IRIS.Granny=RGB(90,120,80)
FS.Mayor={w=.2,h=.8,r=.4,sp=.175,slant=3,iris=.55,brow=RGB(60,44,36),bw=.24,bh=.07,nose=.09,mw=1} IRIS.Mayor=RGB(80,90,120)
FS.Mom={w=.19,h=.92,r=.5,sp=.17,slant=-4,iris=.58,lash=true,brow=RGB(84,42,26),bw=.18,bh=.035,blush=RGB(240,140,130),mw=.8} IRIS.Mom=RGB(120,78,46)
ENV.sunny={13.2,-12,2.6,C3(128,132,140),C3(150,156,166),.2,C3(210,232,255),.8,C3(255,250,238),.25,.25}
ENV.eclipse={0.4,-12,1.1,C3(120,96,140),C3(110,90,140),.3,C3(240,140,100),1.6,C3(255,226,214),.15,.6}
local fans={} for _,x in workspace.Set.lie:GetChildren() do if x.Name=="fan" then fans[#fans+1]={x,x.CFrame} end end
local function crowd(t,a) for i,q in fans do local k=math.floor(q[2].X*1.05)*2.1 q[1].CFrame=q[2]+V(0,a*math.abs(sin(t*7+k)),0) end end
-- body with its own giant head: S is the head size against a normal head
local function big(n,p,yaw,S,ph,am,o,f) o=o or {} local b=who(n,p,yaw,ph,am,o,"smile") local s=(SC[n] or 1)*(o.s or 1) b.Head.Transparency=1 hair(b,false) F["face_"..n].CFrame=CF(0,-300,0)
 local H=n.."H" local HS=s*S SC[H]=1 local r=b.Torso.CFrame local base=(r*CF(0,1*s,0)).Position local m=who(H,V(base.X,base.Y+.6*HS-4.5*HS,base.Z),yaw,0,0,{s=HS,gl=o.gl,tilt=o.tilt,look=o.look},f) local d=(base+V(0,.55*HS,0))-m.Head.Position m.HumanoidRootPart.CFrame=m.HumanoidRootPart.CFrame+d F["face_"..H].CFrame=F["face_"..H].CFrame+d return m end
local function norm(n,...) F[n].Head.Transparency=0 local m=who(n,...) hair(m,true) return m end
local function granny(p,yaw,o,f) return who("Granny",p,yaw,0,0,o or {},f or "smile") end
local function mayor(p,yaw,o,f) local m=who("Mayor",p,yaw,0,0,o or {},f or "stern") put("tophat",m.Head.CFrame*CF(0,.7,0)) put("sash",m.Torso.CFrame) put("bigtache",m.Head.CFrame) return m end
local function town(t,a) crowd(t,a or .15) end
local function deb(o,k,p) for i=1,30 do local a=i*2.4 local v=5+i%5*1.6 put("deb"..i,CF(o+V(cos(a)*v*k,math.max(-14,(p or 9)*k*(1+i%3*.3)-9*k*k),sin(a)*v*k))*A(k*5+i,k*4,i)) end end
local D="sunny"
N("in this world",function(t,k,u) town(t) shoot(L0+V(lerp(2,.4,u),4.4,-8),L0+V(0,4.2,3),lerp(44,38,u)) big("Milo",L0+V(0,0,1.4),0,lerp(1,2.3,pop(k,1.1,1.5)),0,0,{ra=.9,la=-.9},k>1.1 and "shock" or yap(t)) end,"day")
N("your head gets",function(t,k,u) shoot(L0+V(0,4.6,-9),L0+V(0,4.8,3),lerp(44,40,u)) big("Milo",L0+V(0,0,1.4),0,2.3+1.1*pop(k,.25,.6),0,0,{ra=2.2,la=-2.2},"shock") end,"day")
N("and i'm about to",function(t,k,u) town(t,0) shoot(L0+V(lerp(1.2,.3,u),3.9,-4.4),L0+V(0,3.7,1.4),lerp(44,36,u)) norm("Milo",L0+V(0,0,1.4),0,0,0,{ra=lerp(.2,2.2,pop(k,.3,.6)),look=6},yap(t)) end,"day")
N("so nobody lies",function(t,k,u) town(t,0) shoot(T0+V(lerp(-6,6,u),4.6,-22),T0+V(0,4,-8),lerp(46,40,u)) end,D)
N("except my grandpa",function(t,k,u) shoot(T0+V(lerp(17,19.6,u),5.4,-10),T0+V(21.4,5.2,10),lerp(46,38,u)) big("Grandpa",T0+V(21.4,0,11),0,4.6,0,0,{gl=true,ra=2.2+.4*sin(t*7),la=-.3},"bored") end,D)
N("on monday mom",function(t,k,u) shoot(K0+V(lerp(1.4,0,u),5,-8.4),K0+V(-.4,4.2,3),lerp(43,37,u)) who("Mom",K0+V(-2.2,0,4.2),-14,0,0,{ra=1.9,la=-1.2},yap(t)) norm("Milo",K0+V(2.2,.5,4.2),14,0,0,{la=.4,look=-10},"smile") put("crumb",F.Milo.Head.CFrame*CF(0,0,.12)) put("cakeT",CF(K0+V(-.2,3.1,1.2))) end,"day")
N("i said not",function(t,k,u) shoot(L0+V(.2,4,-4.6),L0+V(0,3.7,2),lerp(37,30,u)) norm("Milo",L0+V(0,0,1.4),0,0,0,{ra=1.2,la=-1.2,rout=24,lout=-24},"talk") put("crumb",F.Milo.Head.CFrame*CF(0,0,.12)) end,"day")
N("and my head knocked",function(t,k,u) SHK=k<.7 and .1 or 0 shoot(L0+V(lerp(.8,0,u),4.8,-9),L0+V(0,4.6,3),lerp(44,40,u)) big("Milo",L0+V(0,0,1.4),0,lerp(1,3,pop(k,.1,.5)),0,0,{ra=1.8,la=-1.8},"shock") local g=sm(.35,1,k) put("lampP",CF(L0+V(lerp(2.4,5,g),lerp(3,.8,g*g),.8))*A(0,0,-1.6*g)) end,"day")
N("i said it was the dog",function(t,k,u) shoot(L0+V(0,5,-8.6),L0+V(0,5,3),lerp(43,38,u)) big("Milo",L0+V(0,0,1.4),0,3,0,0,{ra=1.8,la=-.3},yap(t)) end,"day")
N("my head hit",function(t,k,u) SHK=k>.15 and k<.6 and .22 or 0 shoot(L0+V(lerp(-1.4,0,u),4,-11.4),L0+V(0,6.4,3),lerp(50,47,u)) big("Milo",L0+V(0,0,2),0,lerp(3,7.6,pop(k,.05,.4)),0,0,{ra=2.4,la=-2.4},"shock") if k>.15 then deb(L0+V(0,10,-2),(k-.15)*.8,1) end end,"day")
N("i said it was the wind",function(t,k,u) shoot(L0+V(0,5.4,-10.6),L0+V(0,6.4,2),lerp(43,37,u)) big("Milo",L0+V(0,0,2),0,7.6,0,0,{tilt=4*sin(t*5)},yap(t)) end,"day")
N("and my head went through",function(t,k,u) town(t,.1) SHK=.4*math.exp(-k*3) shoot(T0+V(lerp(10,4,u),5,-30),T0+V(0,lerp(12,20,sm(0,.6,k)),20),lerp(46,52,u)) big("Milo",T0+V(0,6,20),0,lerp(7,22,pop(k,.1,.55)),0,0,{},"shock") if k>.1 then deb(T0+V(0,18,12),(k-.1)*1.3,17) end end,D)
N("now the whole",function(t,k,u) town(t,.5) shoot(T0+V(lerp(-9,-4,u),6,-32),T0+V(0,14,10),lerp(54,50,u)) big("Milo",T0+V(0,6,20),0,22,0,0,{},"worry") end,D)
N("a bird made",function(t,k,u) shoot(T0+V(lerp(-5,-1,u),36,-14),T0+V(1,34,18),lerp(42,34,u)) local m=big("Milo",T0+V(0,6,20),0,22,0,0,{},"smile") F.nest:ScaleTo(2.2) put("nest",CF(T0+V(3,37.6+.2*math.abs(sin(t*8)),13))*A(0,.2*sin(t*2),0)) end,D)
N("she was very",function(t,k,u) shoot(T0+V(3.4,41,2),T0+V(3,40.6,13),lerp(38,30,u)) big("Milo",T0+V(0,6,20),0,22,0,0,{},"happy") F.nest:ScaleTo(2.2) put("nest",CF(T0+V(3,37.6+.3*math.abs(sin(t*9)),13))*A(0,.3*sin(t*3),0)) end,D)
N("the mayor shouted",function(t,k,u) town(t,.3) shoot(T0+V(lerp(1.6,.4,u),4.8,-16),T0+V(0,4.6,-6),lerp(40,33,u)) mayor(T0+V(0,0,-7),0,{ra=2.6+.3*sin(t*12),la=-.9},yap(t)) end,D)
N("and i shouted back",function(t,k,u) SHK=.12 town(t,.4) shoot(T0+V(0,12,-30),T0+V(0,20,16),lerp(52,40,u)) big("Milo",T0+V(0,6,20),0,22,0,0,{},math.floor(t/.12)%2==0 and "shock" or "happy") end,D)
N("my head got so",function(t,k,u) town(t,.1) shoot(T0+V(lerp(-6,-2,u),14,-66),T0+V(0,lerp(24,36,u),20),lerp(60,66,u)) big("Milo",T0+V(0,8,24),0,lerp(22,46,sm(.1,1.4,k)),0,0,{},"worry") end,"eclipse")
N("people were having",function(t,k,u) shoot(T0+V(lerp(-18,-19.4,u),5.4,-16),T0+V(-20,3.8,-5),lerp(43,37,u)) for i,n in {"Ava","Dad","Kai"} do who(n,T0+V(-20+(i-2)*2.9,n=="Ava" and .7 or 0,-3),0,0,0,{ra=1.4+.4*sin(t*8+i),la=-.4,look=8*sin(t*3+i),nod=k>.7 and 12 or -6},i==2 and "worry" or "shock") end end,"eclipse")
N("and that's when grandpa",function(t,k,u) town(t,.2) SHK=.1*math.abs(sin(t*9)) shoot(T0+V(lerp(8,4,u),3.4,-32),T0+V(0,lerp(8,11,u),-8),lerp(52,48,u)) local x=lerp(13,0,sm(0,1,u)) local m=big("Grandpa",T0+V(x,0,-4),x>.4 and 50 or 0,8,t*9,.8,{gl=true},"smile") F.bus:ScaleTo(.9) put("bus",m.Head.CFrame*CF(0,5,0)*A(0,0,.05*sin(t*9))) end,D)
N("he said milo",function(t,k,u) shoot(T0+V(-.4,6.6,-19),T0+V(0,7.4,-4),lerp(43,38,u)) local m=big("Grandpa",T0+V(0,0,-4),0,8,0,0,{gl=true,ra=1.2,la=-1.2},yap(t)) F.bus:ScaleTo(.9) put("bus",m.Head.CFrame*CF(0,5,0)) end,D)
N("i told one",function(t,k,u) shoot(T0+V(.6,6.8,-14),T0+V(0,7,-4),lerp(43,36,u)) local m=big("Grandpa",T0+V(0,0,-4),0,8,0,0,{gl=true},math.floor(t/.12)%2==0 and "sadtalk" or "sad") F.bus:ScaleTo(.9) put("bus",m.Head.CFrame*CF(0,5,0)) end,D)
N("i've been in",function(t,k,u) shoot(T0+V(lerp(20,21,u),5,-9),T0+V(21.4,4.6,12),lerp(45,36,u)) big("Grandpa",T0+V(21.4,0,12),0,4.8,0,0,{gl=true,ra=.2,la=-.2,nod=-10},"sad") end,"eclipse")
N("so i took",function(t,k,u) shoot(T0+V(0,14,-28),T0+V(0,20,14),lerp(50,42,u)) big("Milo",T0+V(0,6,20),0,22+1.6*sm(0,.8,u),0,0,{},"shut") end,D)
N("i said i ate",function(t,k,u) shoot(T0+V(-1,16,-20),T0+V(0,19,12),lerp(52,46,u)) big("Milo",T0+V(0,6,20),0,22,0,0,{},math.floor(t/.12)%2==0 and "sadtalk" or "sad") end,D)
N("and i'm really",function(t,k,u) town(t,0) shoot(T0+V(lerp(6,4,u),8,-34),T0+V(0,17,14),lerp(52,46,u)) big("Milo",T0+V(0,6,20),0,22,0,0,{},"cry") end,D)
N("and my head went pop",function(t,k,u) town(t,.6) SHK=k>.5 and .3*math.exp(-(k-.5)*5) or .06 shoot(T0+V(0,7,-26),T0+V(0,lerp(15,5,sm(.6,.9,k)),4),lerp(50,42,u)) if k<.55 then big("Milo",T0+V(0,6,20),0,22+3*k,0,0,{},"shut") else norm("Milo",T0+V(0,0,-2),0,0,0,{ra=2.6,la=-2.6,up=1.6*math.max(0,1-(k-.55)*2)},"happy") conf(T0+V(0,0,-6),t) deb(T0+V(0,14,4),(k-.55)*1.2,8) end end,D)
N("the sun came",function(t,k,u) town(t,1.1) shoot(T0+V(lerp(-5,-1,u),4.4,-20),T0+V(0,4.4,-4),lerp(46,40,u)) norm("Milo",T0+V(0,0,-6),0,0,0,{ra=2.7,la=-2.7,up=.7*math.abs(sin(t*8))},"happy") conf(T0+V(0,0,-10),t) end,D)
N("then i said",function(t,k,u) shoot(T0+V(-1,4.6,-15),T0+V(0,5.6,-4),lerp(47,42,u)) norm("Milo",T0+V(-3.4,0,-6),-50,0,0,{ra=1.6,la=-.2,look=-12},yap(t)) big("Grandpa",T0+V(2,0,-3.4),14,4.4,0,0,{gl=true,ra=.3,la=-.3},"worry") end,D)
N("what was the lie",function(t,k,u) town(t,0) shoot(T0+V(0,3.8,-11),T0+V(0,3.7,-6),lerp(36,29,u)) norm("Milo",T0+V(0,0,-5.6),0,0,0,{ra=1.1,la=-1.1,tilt=6},"stern") end,D)
N("he looked at the floor",function(t,k,u) shoot(T0+V(.4,5,-15),T0+V(0,5.4,-4),lerp(42,34,u)) big("Grandpa",T0+V(0,0,-3.4),0,4.4,0,0,{gl=true,ra=.3,la=-.3,tilt=4*sin(t*2)},"sad") end,D)
N("he looked at the whole",function(t,k,u) town(t,0) shoot(T0+V(lerp(7,-7,u),5,-24),T0+V(0,4.4,-8),44) big("Grandpa",T0+V(0,0,-2),0,4.4,0,0,{gl=true},"worry") end,D)
N("and he said i",function(t,k,u) shoot(T0+V(0,5,-14),T0+V(0,5.6,-4),lerp(41,32,u)) big("Grandpa",T0+V(0,0,-3.4),0,4.4,0,0,{gl=true,ra=.9,la=-.9},yap(t)) end,D)
N("grandma put",function(t,k,u) shoot(K0+V(.3,4.8,-4.4),K0+V(0,4.1,3.4),lerp(37,25,u)) local m=granny(K0+V(0,1.1,3.6),0,{ra=lerp(1.9,1.1,sm(.2,.9,k)),la=-.6},"stern") put("spoon",m["Right Arm"].CFrame*CF(0,-1,-.3)) put("bowl",CF(K0+V(-1.3,3.3,1.4))) end,"day")
N("and that was the day",function(t,k,u) town(t,.9) SHK=.08 shoot(T0+V(lerp(-6,-2,u),4.4,-24),T0+V(0,5.6,-6),lerp(52,46,u)) local x=lerp(-5,4,u) local m=big("Grandpa",T0+V(x,.5*math.abs(sin(t*14)),-5),-62,4.4,t*16,1.2,{gl=true,ra=2.6,la=-2.6},"shock") who("Granny",T0+V(x-6.4,0,-6),-80,t*17,1.2,{ra=2.4+.5*sin(t*16)},"grit") put("spoon",F.Granny["Right Arm"].CFrame*CF(0,-1.4,0)) end,D)
