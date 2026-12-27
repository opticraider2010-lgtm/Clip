local T0,R1,FC,SB,DO=V(8000,302,0),V(9500,302,0),V(11000,302,0),V(12300,302,0),V(13600,302,0) local D="sunny"
ENV.sunny={14.6,24,2.7,C3(104,110,122),C3(134,142,156),.26,C3(206,224,242),1,C3(255,250,240),.1,.18}
ENV.gold={17.1,20,2.5,C3(112,96,98),C3(146,122,116),.32,C3(255,206,160),1.7,C3(255,238,216),.12,.3}
SC.MiloK=.8 for i=1,10 do SC["cit"..i]=.86+(i%4)*.04 end
local GRN,GLD,RED2=C3(90,230,110),C3(255,220,80),C3(255,90,90)
local function lab(id,s,p,z,c) tag(id,s,p,z*1.65,c or C3(255,255,255),cam) used["tag_"..id]=true end
local function bills(o,k,p) for i=1,40 do local a=i*2.4 local v=2.5+i%5*1.3 local y=(p or 15)*k*(1+i%4*.12)-13*k*k put("bill"..i,CF(o+V(cos(a)*v*k*1.5,math.max(.12,y),sin(a)*v*k))*A(k*6+i,i,k*4)) end end
local function rain(o,t,n,w,h) for i=1,n or 40 do local s=2.6+(i%5)*.5 local y=(h or 13)-((t*s+i*1.37)%(h or 13)) put("bill"..i,CF(o+V(sin(i*12.99)*(w or 8)+.8*sin(t*2+i),y+.1,sin(i*7.31)*4+.5*cos(t*1.7+i)))*A(t*2.4+i,i+t,.7*sin(t*3+i))) end end
local function coon(p,yaw,s,t,hat) F.raccoon:ScaleTo(s) local c=CF(p+V(0,.08*math.abs(sin(t*5)),0))*A(0,rad(yaw),.04*sin(t*3)) put("raccoon",c) if hat then F.pot:ScaleTo(s) put("pot",c*CF(0,2.95*s,-.72*s)) end end
-- things carried in a hand follow that hand
local function hold(n,p,sc,l,off) local a=F[n][l and "Left Arm" or "Right Arm"] F[p]:ScaleTo(sc) put(p,a.CFrame*CF(0,-1.05*(SC[n] or 1),0)*(off or CF())) end
local function cz(i,p,yaw,o,f) who("cit"..i,p,yaw,0,0,o or {},f or "happy") end
local function wave(t,i,b) return {ra=2.75+.4*sin(t*10+i*1.7),rout=8*sin(t*10+i*1.7),la=b and -2.6-.35*sin(t*9+i) or -.15-.1*sin(t*3+i)} end
local function soldier(i,p,t,yaw,s) local n="sol"..i used[n]=true pose(F[n],p,yaw or 0,s or 1,t*7,.75,{}) end
local function army(o,t,z,tk) for i=1,10 do local c=(i-1)%5 soldier(i,o+V((c-2)*3.9+(i>5 and 1.2 or 0),0,z+math.floor((i-1)/5)*4.8),t) end if tk then for q,x in {-6,6} do F[q==1 and "tank" or "tank2"]:ScaleTo(1.35) put(q==1 and "tank" or "tank2",CF(o+V(x*.8,.08,z+13))*A(.008*sin(t*15),0,.01*sin(t*17+q))) end end end
local function hy(x,z) return -69+math.sqrt(math.max(0,10000-x*x-(z-330)^2)) end
local function ridge(t,dz) for i=1,10 do local x=(i-5.5)*4.4 local z=316-dz soldier(i,T0+V(x,hy(x,z)-.4,z),t,0,1.5) end for q,x in {-9,9} do F[q==1 and "tank" or "tank2"]:ScaleTo(2.4) put(q==1 and "tank" or "tank2",CF(T0+V(x,hy(x,322-dz)+2.2,325-dz))) end end
local FOUR={"Ava","Milo","Dex","Grandpa"}
local function crowd4(t,z,f) for i,n in FOUR do who(n,T0+V((i-2.5)*3.2,0,z+(i%2)*.9),(2.5-i)*-7,0,0,{gl=n=="Grandpa",ra=.4+.2*sin(t*3+i),la=-.4,look=14*sin(t*1.6+i*2)},f or "worry") end end

ENV.bunk={0,24,1.6,C3(168,184,210),C3(150,166,190),.08,C3(60,80,110),0,C3(228,240,255),.06,.35}
local function bk() game.Lighting.ExposureCompensation=1.15 end
local ST=R1+V(-300,.4,0)
local function gen(p,yaw,o,f) who("General",p,yaw,0,0,o or {},f or "stern") put("gcap",F.General.Head.CFrame*CF(0,.72,0)) put("medal",F.General.Torso.CFrame*CF(.46,.62,-.54)) end
local function rex(p,yaw,o,f) who("Rex",p,yaw,0,0,o or {},f or "smile") end
local function sol(i,p,yaw,o,s) local n="sol"..i used[n]=true pose(F[n],p,yaw or 0,s or 1,0,0,o or {}) end
local function squad(o,t,z,n,fn) for i=1,n or 10 do local c=(i-1)%5 sol(i,o+V((c-2)*3.9+(i>5 and 1.7 or 0),0,z+math.floor((i-1)/5)*3.8),0,fn and fn(i) or {look=10*sin(t*1.4+i)}) end end
local function tk(n,o,s,yaw) F[n]:ScaleTo(s) put(n,CF(o)*A(.008*sin(NOW*15),rad(yaw or 0),.01*sin(NOW*17))) end
N("in thirty days we're",function(t,k,u) SHK=.1 shoot(R1+V(lerp(5,2.5,u),8.6,-22),R1+V(0,5,14),lerp(56,49,u)) army(R1,t,11-4.5*k) for q,x in {-5,5} do tk(q==1 and "tank" or "tank2",R1+V(x,.1,2-4.5*k+q*2),1.35) end end,"gold")
N("attack optic's story",function(t,k,u) shoot(T0+V(lerp(-6,0,u),lerp(46,34,u),lerp(-78,-60,u)),T0+V(0,14,70),lerp(58,52,u)) for i=1,6 do cz(i,T0+V(i%2==0 and 11.4 or -11.4,.1,i*17-3*k),0,{},"smile") end end,D)
N("and you decide",function(t,k,u) shoot(R1+V(.6,3.9,-15.5),R1+V(0,3.7,-8),lerp(42,33,u)) rex(R1+V(0,0,-9),0,{ra=lerp(.3,1.62,pop(k,.1,.4)),la=-.4},yap(t)) sol(1,R1+V(4.2,0,-3.4)) sol(2,R1+V(-4.2,0,-3.4)) end,D)
N("this is their channel",function(t,k,u) shoot(T0+V(-18,5,lerp(-23,-19,u)),T0+V(-18,9.6,-5),lerp(56,52,u)) end,D)
N("and this is their",function(t,k,u) shoot(T0+V(lerp(-3,3,u),lerp(16,22,u),lerp(-34,-14,u)),T0+V(lerp(4,-4,u),4,64),62) for i=1,4 do cz(i,T0+V(i%2==0 and 11.4 or -11.4,.1,14+i*15+3*k),180,{},"smile") end end,D)
N("they have six",function(t,k,u) shoot(T0+V(lerp(-8,8,u),lerp(60,52,u),lerp(-30,-18,u)),T0+V(0,0,92),lerp(60,54,u)) end,D)
N("and a raccoon",function(t,k,u) shoot(T0+V(.4,2.7,lerp(-16,-12.6,u)),T0+V(0,2.1,-7),lerp(38,30,u)) coon(T0+V(0,.08,-7),5*sin(t*2),1.05,t,true) end,D)
N("we have a stadium",function(t,k,u) shoot(R1+V(lerp(-250,-280,u),lerp(96,80,u),-92),R1+V(-300,0,58),lerp(56,50,u)) end,D)
N("an airport",function(t,k,u) shoot(R1+V(lerp(330,316,u),9,-70),R1+V(lerp(334,300,u),lerp(14,28,u),40),lerp(60,64,u)) put("jet",CF(R1+V(lerp(372,284,u),lerp(1,34,u*u),38))*A(0,rad(90),0)*A(.26*sm(.1,.6,u),0,0)) end,D)
N("and an army",function(t,k,u) SHK=.1 shoot(R1+V(lerp(-6,-3,u),9.5,-22),R1+V(0,6,14),lerp(58,50,u)) army(R1,t,12-4.5*k) for q,x in {-4.6,4.6} do tk(q==1 and "tank" or "tank2",R1+V(x,.1,3-4.5*k+q*2),1.35) end end,D)
N("so this should be",function(t,k,u) shoot(R1+V(lerp(1.5,0,u),4.2,-19),R1+V(0,3.7,-8),lerp(44,38,u)) rex(R1+V(-2.2,0,-9),-8,{ra=.4,la=-2.2,look=8},yap(t)) gen(R1+V(2.4,0,-8.4),10,{ra=.5,la=-.5,nod=6},"smile") sol(1,R1+V(6,0,-3)) sol(2,R1+V(-6,0,-3)) end,D)
N("wrong",function(t,k,u) SHK=.35*math.exp(-k*6) shoot(R1+V(0,3.9,-13.4),R1+V(0,3.9,-8),lerp(36,30,u)) rex(R1+V(0,0,-9),0,{ra=.6,la=-.6},"shock") end,D)
N("we spent almost",function(t,k,u) shoot(R1+V(lerp(3,1,u),5,-27),R1+V(0,3.8,-6),lerp(50,45,u)) local s=lerp(1.45,.3,sm(.1,.85,u)) F.pile:ScaleTo(s) put("pile",CF(R1+V(0,.1,-5))*A(0,.3+k*.8,0)) rex(R1+V(6.4,0,-10),30,{ra=2.6,la=-2.6},"shock") gen(R1+V(-6.4,0,-10),-24,{ra=.3,la=-.3,look=-20},"worry") end,D)
N("we only have a",function(t,k,u) shoot(R1+V(lerp(3,1,u),4.6,-25),R1+V(0,3.4,-7),lerp(47,41,u)) F.pile:ScaleTo(.72) put("pile",CF(R1+V(0,.08,-6))) rex(R1+V(3.7,0,-10),16,{ra=1.4,la=-1.5},yap(t)) sol(1,R1+V(-3.7,0,-10),-16,wave(t,1)) end,D)
N("and fifty soldiers",function(t,k,u) shoot(ST+V(lerp(-16,-6,u),lerp(13,9,u),24),ST+V(0,2,62),lerp(58,52,u)) end,D)
N("here's how",function(t,k,u) shoot(R1+V(1,4,-15.4),R1+V(0,3.7,-8),lerp(44,38,u)) rex(R1+V(0,0,-8-1.1*math.min(k,1)),2,{ra=1.1+.2*sin(t*6),la=-1.1-.2*sin(t*6)},yap(t)) end,D)
N("every view",function(t,k,u) shoot(R1+V(-3.4,4,-17),R1+V(0,3.4,-8),lerp(43,36,u)) rex(R1+V(-.8,0,-8.6),-8,{ra=1.75+.12*sin(t*8),la=-2.75-.4*sin(t*10),nod=-4},k<.35 and "shock" or "happy") hold("Rex","cash1",.62,false,A(pi/2,0,0)) sol(1,R1+V(3.6,0,-6),24,{look=22,nod=-10}) end,D)
N("every like",function(t,k,u) shoot(R1+V(lerp(3,1.6,u),3.8,-22),R1+V(0,3.5,-8),lerp(49,43,u)) rex(R1+V(0,0,-10),4,wave(t,0,true),"happy") hold("Rex","cash1",.95,false,A(pi/2,0,0)) hold("Rex","cash2",.95,true,A(pi/2,0,0)) for i=1,4 do sol(i,R1+V((i-2.5)*4,0,-4.6),0,wave(t,i)) end for i=3,8 do F["cash"..i]:ScaleTo(1) put("cash"..i,CF(R1+V(-.9+((i-3)%2)*1.75,.34+math.floor((i-3)/2)*.52,-12.6))*A(0,.1*i,0)) end end,D)
N("every comment",function(t,k,u) local y=math.min(1,(k/.4)^2) local h=k>.4 and .18*math.abs(sin(t*8)) or 0 SHK=k>.4 and .16*math.exp(-(k-.4)*8) or 0 shoot(R1+V(2.6,3.8,-19),R1+V(0,3.3,-8),lerp(46,40,u)) gen(R1+V(0,h,-8.6),0,{ra=1.45,la=-1.45,nod=k<.4 and 24 or 0},k<.4 and "shock" or "happy") F.bag:ScaleTo(.62) put("bag",CF(R1+V(0,lerp(12,1.75,y)+h,-10.2))*A(0,.24,.05*sin(t*8))) sol(1,R1+V(4.4,0,-5),12,wave(t,1)) sol(2,R1+V(-4.4,0,-5),-12,wave(t,3)) end,D)
N("every share",function(t,k,u) local y=math.min(1,(k/.32)^2) SHK=k>.32 and .4*math.exp(-(k-.32)*5) or 0 shoot(R1+V(lerp(-5,-2,u),5.2,-29),R1+V(0,4.6,-6),lerp(53,47,u)) F.pile:ScaleTo(1.45) put("pile",CF(R1+V(0,lerp(24,.08,y),-5))*A(0,.3,0)) rex(R1+V(2.2,k>.3 and .9*math.abs(sin(t*7)) or 0,-12.6),12,{ra=2.7+.2*sin(t*9),la=-2.7-.2*cos(t*9)},k<.3 and "shock" or "happy") gen(R1+V(-5.4,k>.3 and .7*math.abs(sin(t*7+1)) or 0,-12.6),-12,{ra=2.6,la=-2.6},k<.3 and "shock" or "happy") for i=1,2 do sol(i,R1+V(i==1 and 9.4 or -9.4,0,-5),0,{ra=2.7+.2*sin(t*9+i),la=-2.7-.2*cos(t*9+i),up=k>.3 and .9*math.abs(sin(t*7+i)) or 0}) end if k>.32 then rain(R1+V(0,0,-8),t,40,9,16) end end,D)
N("and every subscriber",function(t,k,u) if k>2 then rain(R1+V(-1,0,-9),t,40,8,15) end shoot(R1+V(lerp(3,1,u),8.2,-36),R1+V(-.6,3,-6),lerp(50,45,u)) F.safe:ScaleTo(.6) put("safe",CF(R1+V(-4.6,.08,-14))*A(0,-.5,0)) local z=math.max(0,14-6.5*k) for i=1,10 do local c=(i-1)%5 local p=R1+V((c-2)*3.9+(i>5 and 1.8 or 0),0,-6+z+math.floor((i-1)/5)*4) if z>0 then soldier(i,p,t) else sol(i,p,0,wave(t,i)) end end end,D)
N("their town gets",function(t,k,u) SHK=.05 shoot(T0+V(lerp(8,3,u),8,-37),T0+V(0,4,-6),lerp(54,49,u)) F.wallp:ScaleTo(1) put("wallp",CF(T0+V(0,lerp(-7.4,.1,sm(0,.8,u)),-3))) who("Milo",T0+V(5.4,0,-12),150,0,0,{ra=2.6,la=-2.6-.3*sin(t*9)},"happy") coon(T0+V(-1,.08,-14),20*sin(t*2),1,t,true) for i=1,3 do cz(i,T0+V(-10+i*2.8,0,-11-i),190,{ra=1.45+.4*sin(t*9+i*2),la=-.3},"smile") end end,D)
N("and there's something",function(t,k,u) shoot(T0+V(20,lerp(10.4,7.6,u),lerp(-13,-9.4,u)),T0+V(20,1.8,-4),lerp(42,31,u)) local g=.5+.5*sin(t*6) F.glow.Transparency=.15+.35*g put("glow",CF(T0+V(20,2.72,-4))*A(0,0,pi/2)) end,"night")
N("our general wants",function(t,k,u) bk() shoot(SB+V(lerp(-6,-3,u),6.4,-21),SB+V(0,3.8,-4),lerp(50,44,u)) F.map:ScaleTo(1) put("map",CF(SB+V(0,3,-8))) gen(SB+V(0,0,-2.6),0,{ra=1.1,la=-1.1,nod=-16},"stern") rex(SB+V(6.6,0,-6),62,{look=20,ra=.3,la=-.3},"worry") sol(1,SB+V(-6.8,0,-6),-62) end,"bunk")
N("but he won't",function(t,k,u) bk() shoot(SB+V(.5,4.1,lerp(-11.6,-9.8,u)),SB+V(0,4,-2.6),lerp(36,29,u)) gen(SB+V(0,0,-2.6),0,{look=26*sin(t*4.5),ra=.2,la=-.2},"stern") end,"bunk")
N("in thirty days we",function(t,k,u) SHK=.05 shoot(T0+V(lerp(8,3,u),lerp(62,57,u),lerp(368,360,u)),T0+V(0,12,190),lerp(50,44,u)) ridge(t,3*k) end,"gold")
N("today we can",function(t,k,u) shoot(R1+V(0,4.4,-23),R1+V(0,3.6,-8),lerp(47,41,u)) F.pile:ScaleTo(.66) put("pile",CF(R1+V(-2.6,.08,-7))) rex(R1+V(3.4,0,-9.5),14,{ra=1.1,la=-1.5-.15*sin(t*6),look=8},yap(t)) end,D)
N("option one",function(t,k,u) shoot(FC+V(lerp(-18,-7,u),lerp(18,10,u),lerp(-44,-30,u)),FC+V(0,lerp(20,18,u),40),lerp(70,68,u)) tk("tank",FC+V(0,.1,22-7*k),1.7) end,D)
N("more tanks",function(t,k,u) SHK=.12 shoot(FC+V(lerp(-9,-5,u),5,-30),FC+V(0,5,0),lerp(58,52,u)) for q=1,3 do tk(({"tank","tank2","tank3"})[q],FC+V((q-2)*11,.1,(q==2 and -4 or 4)-5*k),1.7) end end,D)
N("but they will",function(t,k,u) SHK=.14 shoot(T0+V(lerp(-2,2,u),4.2,-21),T0+V(0,3.4,-8),lerp(47,42,u)) for i,n in FOUR do who(n,T0+V((i-2.5)*3.2,0,-8.5+(i%2)*.9),0,0,0,{gl=n=="Grandpa",ra=i%2==0 and 2.5 or .3,la=i%2==0 and -.3 or -2.5,look=(i%2==0 and 1 or -1)*24},i==2 and "shock" or "worry") end coon(T0+V(7.2,.08,-9),0,.9,t,true) end,D)
N("option two",function(t,k,u) shoot(DO+V(lerp(-13,-5,u),lerp(5,7,u),lerp(-26,-19,u)),DO+V(0,lerp(12,18,u),20),lerp(66,62,u)) sol(1,DO+V(7,.1,9)) sol(2,DO+V(-7,.1,9)) end,"gold")
N("spies tell us",function(t,k,u) bk() shoot(SB+V(lerp(-5,-1,u),6.2,-22),SB+V(0,7,8),lerp(60,54,u)) for i,x in {-15,15} do sol(i,SB+V(x,0,4.4),180,{ra=1.3+.1*sin(t*13),la=-1.3-.1*cos(t*13)}) end rex(SB+V(-3,0,0),160,{ra=1.7,la=-.2},"smile") gen(SB+V(3,0,0),200,{ra=.3,la=-.3},"stern") end,"bunk")
N("what they build",function(t,k,u) bk() shoot(SB+V(0,7,lerp(-6,0,u)),SB+V(0,11.4,16),lerp(48,40,u)) rex(SB+V(0,0,8),180,{ra=2,la=-.2,nod=14},"smile") end,"bunk")
N("but spies can't",function(t,k,u) local h=math.abs(sin(t*5)) SHK=.1*h shoot(T0+V(lerp(7,4,u),5,-28),T0+V(0,3.6,-6),lerp(50,45,u)) F.wallp:ScaleTo(1) put("wallp",CF(T0+V(0,.1,-3))) for i=1,3 do sol(i,T0+V((i-2)*4.4,0,-6.2-.8*h),180,{ra=1.5,la=-1.5,lean=14}) end rex(T0+V(7.6,0,-11),30,{ra=2.4,la=-.2},"worry") end,D)
N("or comment something",function(t,k,u) shoot(R1+V(lerp(-2,0,u),4.6,-25),R1+V(0,6.2,-8),lerp(48,41,u)) put("signQ",CF(R1+V(0,9.4+.15*sin(t*5),-6))*A(0,.08*sin(t*4),0)) rex(R1+V(3.9,0,-10),26,{ra=1.4,la=-.2,look=20,nod=16},"smile") gen(R1+V(-3.9,0,-10),-26,{ra=.4,la=-1.4,look=-20,nod=16},"smile") end,D)
N("the top comment",function(t,k,u) local g=1-math.min(1,(k/.5)^2) SHK=k>.5 and .35*math.exp(-(k-.5)*6) or 0 shoot(R1+V(lerp(5,1,u),5,-33),R1+V(0,6.6,-8),lerp(50,44,u)) put("signC",CF(R1+V(0,9.8+24*g,-8))) rex(R1+V(5,0,-13),16,wave(t,1,true),"happy") sol(1,R1+V(-5,0,-13),-16,wave(t,4,true)) end,D)
N("come back tomorrow",function(t,k,u) shoot(R1+V(0,4.4,-26),R1+V(0,3.8,-8),lerp(48,43,u)) rex(R1+V(-1.9,0,-9),0,wave(t,1),yap(t)) gen(R1+V(1.9,0,-9),0,wave(t,2),"smile") for i=1,5 do sol(i,R1+V((i-3)*3.7,0,-3.6),0,wave(t,i+3)) end end,"gold")
N("and see if",function(t,k,u) shoot(R1+V(lerp(-2,2,u),lerp(6,9,u),lerp(-24,-28,u)),R1+V(0,16,60),lerp(60,54,u)) rex(R1+V(-1.9,0,-9),180) gen(R1+V(1.9,0,-9),180) for q,x in {-9,9} do tk(q==1 and "tank" or "tank2",R1+V(x,.1,-2),1.35,180) end end,"gold")
N("optic's story we're",function(t,k,u) SHK=.14 shoot(R1+V(lerp(-3,0,u),4.4,-24),R1+V(0,7.4,8),lerp(58,52,u)) army(R1,t,12-4*k) for q,x in {-4.6,4.6} do tk(q==1 and "tank" or "tank2",R1+V(x,.1,2-4*k+q*2),1.35) end end,"gold")
