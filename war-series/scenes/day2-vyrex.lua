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

ENV.mid={0.4,-12,3.2,C3(168,174,214),C3(160,168,214),.3,C3(92,112,184),1.3,C3(230,236,255),.14,.16}
ENV.news={14,-12,1.1,C3(206,208,226),C3(200,204,224),.12,C3(230,240,255),.5,C3(250,250,255),.14,.22}
ENV.bunk={0,24,1.6,C3(168,184,210),C3(150,166,190),.08,C3(60,80,110),0,C3(228,240,255),.06,.35}
local function bk() game.Lighting.ExposureCompensation=1.15 end
local ST=R1+V(-300,.4,0)
local function gen(p,yaw,o,f) who("General",p,yaw,0,0,o or {},f or "stern") put("gcap",F.General.Head.CFrame*CF(0,.72,0)) put("medal",F.General.Torso.CFrame*CF(.46,.62,-.54)) end
local function rex(p,yaw,o,f) who("Rex",p,yaw,0,0,o or {},f or "smile") end
local function sol(i,p,yaw,o,s) local n="sol"..i used[n]=true pose(F[n],p,yaw or 0,s or 1,0,0,o or {}) end
local function squad(o,t,z,n,fn) for i=1,n or 10 do local c=(i-1)%5 sol(i,o+V((c-2)*3.9+(i>5 and 1.7 or 0),0,z+math.floor((i-1)/5)*3.8),0,fn and fn(i) or {look=10*sin(t*1.4+i)}) end end
local function tk(n,o,s,yaw) F[n]:ScaleTo(s) put(n,CF(o)*A(.008*sin(NOW*15),rad(yaw or 0),.01*sin(NOW*17))) end

FS.Bob={w=.25,h=1.02,r=.5,sp=.2,slant=0,iris=.5,brow=RGB(230,90,20),bw=.26,bh=.075,nose=.1} IRIS.Bob=RGB(60,150,90) SC.Bob=1 BARE=BARE or {}
local NR=V(15200,302,0) local DOO=DO
local function sh(p,l,f) shoot(p,l,f) end
local function hd(n,p,off) put(p,F[n]["Right Arm"].CFrame*CF(0,-1.05,0)*(off or A(-pi/2,0,0))) end
local function bob(p,yaw,o,f) o=o or {} who("Bob",p,yaw,0,0,o,f or "happy") local H=F.Bob.Head.CFrame if o.hat then put("bhelm",H) else put("bhair",H) end put("bstache",H) if not o.bush then put("btie",F.Bob.Torso.CFrame) end if not o.nomic then hd("Bob",o.carrot and "carrot" or "mic") end end
local function burst(id,n,o,k,v0,g) if k<0 or k>2.2 then return end for i=1,n do local a,b=i*2.4,(i%7)/7 local v=v0+(i%5)*v0*.22 local y=(1.4+b*1.6)*v*.5*k-(g or 13)*k*k local p=o+V(cos(a)*v*k,y,sin(a)*v*k*.6) put(id..i,CF(p.X,math.max(o.Y-6.6,p.Y),p.Z)*A(k*7+i,k*5+i,i)) end end
local function room(o) o=o or {} game.Lighting.ExposureCompensation=-.75 if not o.nosign then put("nsign",CF(NR+V(-5.6,10.4,11.7))) end if not o.nodesk then put("deskL",CF(NR)) put("deskR",CF(NR)) end if o.pane then put("npane",CF(NR+V(5.6,7.4,11.9))) end end
local function drops(o,t,w,hh) for i=1,16 do local q=(t*1.5+i*.137)%1 put("drop"..i,CF(o+V(sin(i*7.7)*w,-q*hh,cos(i*5.1)*w*.4))) end end
local function fly(o,u,k) local p=o+V(lerp(-8,8,u),2.5+7.5*sin(u*pi),0) o={still=true,ra=2.9+.3*sin(k*22),la=-2.7+.3*sin(k*19),rl=.7*sin(k*18),ll=-.7*sin(k*18),lean=-50-k*200} bob(p,-90,o,"shock") end
-------- Day 2 helpers
local RC=T0+V(-1.7,.1,-5)            -- the raccoon's spot
local function rc(t,y,s,tilt) F.raccoon:ScaleTo(1.35) put("raccoon",CF(RC)*A(0,rad(y),tilt or 0)) F.pot:ScaleTo(1.35) put("pot",CF(RC)*A(0,rad(y),tilt or 0)*CF(0,3.98,-.97)) end
local GP,SY=V(17600,302,0),V(16600,302,0) local HO=SY+V(0,0,22)
for i=11,24 do SC["cit"..i]=.86+(i%4)*.04 end SC.Grandma,SC.Farmer,SC.Gray=.92,1,1.02
FS.Grandma={w=.19,h=1,r=.5,sp=.17,slant=3,iris=.62,lash=true,brow=RGB(214,214,222),bw=.19,bh=.05,bushy=true,lines=true,nose=.08,blush=RGB(240,150,150),mw=.9} IRIS.Grandma=RGB(110,90,170)
FS.Farmer={w=.19,h=.9,r=.5,sp=.17,slant=0,iris=.55,brow=RGB(150,80,40),bw=.22,bh=.07,bushy=true,nose=.1,freckles=true,gap=true,mw=1.15} IRIS.Farmer=RGB(90,150,70)
FS.Gray={w=.15,h=.6,r=.4,sp=.165,slant=6,iris=.45,droop=.32,brow=RGB(44,44,50),bw=.2,bh=.05,nose=.09,mw=.7} IRIS.Gray=RGB(130,140,150)
FS.Rex=table.clone(FS.Milo) FS.Rex.btilt=24
local AR=A(-pi/2,0,0)
local function tm(q) q=q:split(" ") for i=1,#WL do local ok=true for j,w in q do if not WL[i+j-1] or WL[i+j-1][3]:gsub("[^%a%d]","")~=w then ok=false break end end if ok then return WL[i][1],WL[i+#q-1][2] end end error("no words "..table.concat(q," ")) end
local function on(n,p,part,sc,off) F[p]:ScaleTo(sc or SC[n] or 1) put(p,F[n][part or "Torso"].CFrame*(off or CF())) end
local function vest(n,i) on(n,"vest"..i,"Torso",SC[n] or 1) end
local function gun(n,i,l) hold(n,"gun"..i,(SC[n] or 1)*.95,l,AR) end
local function gma(p,yaw,o,f) o=o or {} who("Grandma",p,yaw,0,0,o,f or "happy") on("Grandma","ghair","Head") if o.sun then on("Grandma","gsun","Head") end if o.vest then vest("Grandma",12) end end
local function farm(p,yaw,o,f) who("Farmer",p,yaw,0,0,o or {},f or "happy") on("Farmer","shat","Head") end
local function gray(p,yaw,ph,am,o,f) o=o or {} who("Gray",p,yaw,ph or 0,am or 0,o,f or "bored") on("Gray","gfed","Head",1.02) on("Gray","gcoat","Torso",1.02) if o.case then F.scase:ScaleTo(1) put("scase",F.Gray["Left Arm"].CFrame*CF(0,-1.9,0)) end end
local function dic(p,yaw,o,f) who("Rex",p,yaw,0,0,o or {},f or "stern") F.gcap:ScaleTo(1) F.medal:ScaleTo(1) put("gcap",F.Rex.Head.CFrame*CF(0,.72,0)) put("medal",F.Rex.Torso.CFrame*CF(.46,.62,-.54)) end
local function walk(i,p,yaw,t,f,o) who("cit"..i,p,yaw,t*8+i,.7,o or {},f or "happy") end
local function crackle(k,w) for i=1,26 do local s=i%2==0 and 1 or -1 local n=math.floor((i-1)/2) local g=sm(n*.055,n*.055+.5,k) local function zz(j) return (1.9*sin(j*2.3+s)+.9*sin(j*5.1))*math.min(1,j*.4) end local x0,x1=s*(20+n*5),s*(25+n*5) local z0,z1=zz(n),zz(n+1) local x,z=(x0+x1)/2,(z0+z1)/2 local m=F["crk"..i] local a=CF(HO+V(z,(n<2 and .68 or .22)+n*.004,x))*A(0,math.atan2(-(x1-x0),z1-z0),0) local wd=math.max(.05,g*w*(1.15-n*.05)) local P=m:GetChildren() for _,pt in P do local ne=pt.Material==Enum.Material.Neon pt.Size=V(6.4,.32,ne and wd*.34 or wd) if ne then pt.Color=C3(104,34,190) end end used["crk"..i]=g>0 or nil if g>0 then for _,pt in P do pt.CFrame=a+V(0,pt.Material==Enum.Material.Neon and .16 or 0,0) end end
 if g>0 then put("shr"..i,a*CF(0,.15+.5*g,(i%4<2 and 1 or -1)*(wd*.5+.9))*A((i%4<2 and -1 or 1)*.5*g,i,.2*sin(i))) end end end
-------- VYREX DAY 2
local DK=SB+V(0,0,-5) local BT=DK+V(2,2.36,-.7)
local function desk(pr) F.desk:ScaleTo(.64) put("desk",CF(DK)) F.btnp:ScaleTo(.42) put("btnp",CF(BT)) F.btnr:ScaleTo(.42) put("btnr",CF(BT+V(0,1.44-.23*(pr or 0),0))) end
local function bk2() game.Lighting.ExposureCompensation=.95 end
local function doors(o) put("sdL",CF(HO+V(-o,.9,0))) put("sdR",CF(HO+V(o,.9,0))) end
local function work(t) F.excav:ScaleTo(1) put("excav",CF(SY+V(33,.1,14))*A(0,.8+.5*sin(t*1.3),0)) put("dump",CF(SY+V(-32+2*sin(t*.8),.1,4))*A(0,-.9,0)) end
local _,E1=tm("so watch this") local E0=tm("you told us")
N("you told us",function(t,k,u) bk2() sh(SB+V(lerp(2.4,.6,u),6,lerp(-17.4,-15,u)),SB+V(.2,4.3,-3),lerp(45,40,u)) desk() dic(DK+V(-.4,.5,2.3),0,{ra=2.7+.2*sin(t*14),la=-1.3,lean=8},yap(t)) sol(1,DK+V(-7.4,0,3),-24,{look=-20}) sol(2,DK+V(7.4,0,3),24,{look=20}) end,"bunk")
N("so watch this",function(t,k,u) bk2() local h=sm(E1-.42,E1-.2,t) SHK=t>E1-.2 and .3*math.exp(-(t-E1+.2)*6) or 0 sh(BT+V(lerp(1.6,.8,u),3.6,-8.4),BT+V(-.4,1.2,1.6),lerp(46,40,u)) desk(h) dic(DK+V(1.3,.5,1.7),0,{ra=lerp(3,1.25,h),la=-.9,lean=lerp(-4,-16,h)},yap(t)) end,"bunk")
N(E1+.25,function(t,k,u) bk2() sh(SB+V(lerp(.8,.2,u),5.8,-17),SB+V(-.4,4.3,-3),lerp(44,39,u)) desk(k<.9 and 1 or 0) dic(DK+V(1.1,.5,2.2),0,{ra=.9,la=-.7,look=k<.9 and 0 or 30*sin((k-.9)*4)},"shock") sol(1,DK+V(-4.6,0,3),-14,{look=k>1 and -30 or 0}) sol(2,DK+V(7.4,0,3),24,{look=20}) end,"bunk")
N("um sir",function(t,k,u) bk2() sh(SB+V(lerp(-2,-1.4,u),5.8,-16),SB+V(-1.4,4.5,-3),lerp(43,38,u)) desk() sol(1,DK+V(-3.7,.5,2.4),-40,{ra=1.4+.15*sin(t*8),la=-.3,look=-20,nod=5*sin(t*9)}) dic(DK+V(.7,.5,2.2),k>.5 and 40 or 0,{ra=.3,la=-.3,look=k>.5 and 20 or 0},k<1.2 and "stern" or "sad") end,"bunk")
N("yesterday we had",function(t,k,u) sh(R1+V(lerp(4,1,u),5,-24),R1+V(0,3.5,-6),lerp(49,43,u)) F.pile:ScaleTo(.5) put("pile",CF(R1+V(0,.08,-7))) dic(R1+V(4,0,-9.6),18,{ra=.4,la=-1.4},"stern") for i=1,5 do sol(i,R1+V((i-3)*4,0,-2),0,{look=10*sin(t*1.4+i)}) end end,D)
N("today we have",function(t,k,u) local s=lerp(.5,1.3,sm(0,2,k)) SHK=.05 sh(R1+V(lerp(-6,-1,u),5.4,-30),R1+V(0,5,-6),lerp(54,49,u)) F.pile:ScaleTo(s) put("pile",CF(R1+V(0,.08,-4))*A(0,.3,0)) dic(R1+V(6.4,0,-12),16,{ra=2.7+.2*sin(t*9),la=-2.7,up=.8*math.abs(sin(t*7))},"happy") for i=1,4 do sol(i,R1+V(({-6,-9.4,9.8,-2})[i],0,({-11,-5,-4,3})[i]),0,{ra=2.7+.2*sin(t*9+i),la=-2.7,up=.7*math.abs(sin(t*7+i))}) end rain(R1+V(0,0,-8),t,40,9,17) end,D)
N("and a hundred ninety",function(t,k,u) SHK=.07 sh(R1+V(lerp(-7,-2,u),lerp(12,9,u),-24),R1+V(0,3,14),lerp(58,53,u)) for i=1,20 do local c=(i-1)%5 soldier(i,R1+V((c-2)*4+(math.floor((i-1)/5)%2)*1.2,0,6+math.floor((i-1)/5)*4.8-4.5*k),t) end end,D)
N("and the top",function(t,k,u) local g=1-math.min(1,(k/.4)^2) SHK=k>.4 and .3*math.exp(-(k-.4)*6) or 0 sh(R1+V(lerp(2.4,.4,u),5.8,lerp(-28,-25,u)),R1+V(0,6.8,-6),45) put("cardV",CF(R1+V(0,8.4+24*g,-6))*A(0,.05*sin(t*2),0)) dic(R1+V(3.8,0,-10.6),30,{ra=1.4,la=-.3,look=20,nod=22},"smile") sol(1,R1+V(-3.8,0,-10.6),-30,{look=-20}) end,D)
N("the nuke costs",function(t,k,u) bk2() sh(SB+V(0,5.8,lerp(-16,-13.4,u)),SB+V(0,6.4,-3),lerp(46,41,u)) dic(SB+V(0,0,-4),0,{ra=2.6,la=-2.6,tilt=3*sin(t*20)},k>.7 and "shock" or "smile") lab("bil","$1,000,000,000",SB+V(0,9.2,-4),2.35*pop(k,.5,.85),RED2) sol(1,SB+V(5.4,0,0),14,{look=16}) sol(2,SB+V(-5.4,0,0),-14,{look=-16}) end,"bunk")
N("so we're going",function(t,k,u) bk2() sh(SB+V(lerp(-6,-3,u),8,-19),SB+V(0,3.8,-5),lerp(47,42,u)) F.map:ScaleTo(1) put("map",CF(SB+V(0,3,-8))) dic(SB+V(0,0,-2.8),0,{ra=1.2+.25*sin(t*7),la=-1.1,nod=-16},"smile") sol(1,SB+V(5.6,0,-5),50,{look=16}) sol(2,SB+V(-5.6,0,-5),-50,{look=-16}) end,"bunk")
N("and first it",function(t,k,u) sh(SY+V(lerp(8,5,u),6,-46),SY+V(0,9,20),lerp(58,52,u)) dic(SY+V(0,.1,-32),0,{ra=2.2,la=-1.4},yap(t)) sol(1,SY+V(5,.1,-28),14,{ra=2.6}) sol(2,SY+V(-5,.1,-28),-14,{la=-2.6}) work(t) end,D)
N("we dug the",function(t,k,u) SHK=.05 sh(HO+V(lerp(-44,-26,u),lerp(66,52,u),lerp(-62,-48,u)),HO+V(0,-8,2),lerp(58,52,u)) work(t) for i=1,12 do local a=i*.52+.1 sol(i,HO+V(26.5*sin(a),.6,-26.5*cos(a)),math.deg(-a)+180,{ra=1.6+.7*sin(t*7+i),la=-1.2}) end end,D)
N("steel walls",function(t,k,u) sh(HO+V(4*sin(t),lerp(-2,-20,u),4*cos(t)),HO+V(0,-70,1),lerp(78,70,u)) end,D)
N("giant doors",function(t,k,u) local o=lerp(20,0,sm(.1,.95,u)) SHK=u>.9 and .25 or .05 sh(HO+V(lerp(-20,-12,u),lerp(40,34,u),lerp(-52,-44,u)),HO+V(0,0,0),lerp(56,50,u)) doors(o) work(t) for i=1,4 do sol(i,HO+V((i-2.5)*7,.6,-28),180,{ra=2.6+.3*sin(t*9+i)}) end end,D)
N("one quarter of",function(t,k,u) sh(SY+V(lerp(26,8,u),lerp(9,14,u),lerp(-52,-44,u)),HO+V(0,8,10),lerp(58,54,u)) doors(0) work(t) for i=1,8 do sol(i,SY+V((i-4.5)*5,.1,-14+(i%2)*2),0,{ra=1.6+.8*sin(t*8+i),la=-1.3}) end end,D)
N("we have a",function(t,k,u) sh(SY+V(lerp(-2,0,u),3.4,-34),SY+V(0,7,6),lerp(54,48,u)) doors(0) dic(SY+V(0,.1,-20),0,{ra=2.8+.2*sin(t*9),la=-2.8},"happy") for i=1,8 do local s=i%2==0 and 1 or -1 sol(i,SY+V(s*(3+i*1.5),.1,-16+i*.6),s*8,wave(t,i,true)) end rain(SY+V(0,0,-20),t,24,8,15) end,D)
do local B0,B1=tm("finally my button") local SL=B1+.35 local PP=SY+V(-6.6,.1,-17)
local function set2(t) local h=sm(SL-.2,SL,t) doors(0) F.btnp:ScaleTo(.7) put("btnp",CF(SY+V(3.4,.1,-19))) F.btnr:ScaleTo(.7) put("btnr",CF(SY+V(3.4,2.5-.36*h*(1-sm(SL+.4,SL+.7,t)),-19))) F.potty:ScaleTo(1) put("potty",CF(PP)) F.pdoor:ScaleTo(1) local o=sm(SL+.35,SL+.65,t) put("pdoor",CF(PP+V(2.35,0,-2.5))*A(0,1.9*o,0)) sol(3,PP+V(0,-.3,.6),0,{rl=1.5,ll=-1.5,ra=t>SL+.5 and 2.5+.3*sin(t*14) or .8,la=t>SL+.5 and -2.5-.3*sin(t*14) or -.8}) dic(SY+V(4.4,.1,-16.4),t<SL+.4 and 8 or -40,{ra=lerp(2.9,1.35,h),la=-.8,lean=-10*h,look=t<SL+.5 and 0 or -34},t<SL and yap(t,true) or t<SL+.4 and "happy" or "shock") sol(1,SY+V(9.6,.1,-14),14,{}) end
N("finally my button",function(t,k,u) SHK=t>SL and .22*math.exp(-(t-SL)*6) or 0 sh(SY+V(lerp(2.6,2,u),5.2,lerp(-36,-33,u)),SY+V(1.4,4.6,-17),lerp(47,43,u)) set2(t) end,D)
N(SL+.32,function(t,k,u) sh(SY+V(lerp(-3.4,-5,u),5.4,-31.6),SY+V(-6,4.8,-17),lerp(45,38,u)) set2(t) end,D)
N("the button still",function(t,k,u) sh(SY+V(lerp(2.6,3.4,u),5,-29),SY+V(3.8,4.8,-17),lerp(42,35,u)) set2(t) dic(SY+V(4.4,.1,-15.8),0,{ra=2.35,la=-.4,rout=-24,nod=-16,look=8*sin(t*5)},"sad") end,D) end
N("and then somebody",function(t,k,u) sh(HO+V(lerp(2.4,1,u),7,lerp(-42,-37,u)),HO+V(0,3,-18),lerp(44,37,u)) doors(5) bob(HO+V(0,lerp(-6,-1.2,sm(.3,1,u)),-17.4),0,{ra=2.9+.2*sin(t*8),la=-2.6,nod=8},"happy") for i=1,2 do sol(i,HO+V(i==1 and 9 or -9,.6,-25.4),i==1 and -70 or 70,{ra=2.4,la=-2.4}) end end,D)
N("sir sir",function(t,k,u) sh(SY+V(lerp(-1.4,-.4,u),5,-33),SY+V(0,4.6,-20),lerp(43,37,u)) doors(3) dic(SY+V(3,.1,-20),30,{ra=.5,la=-.5,look=24},"stern") bob(SY+V(-2.4+.8*(1-sm(0,.4,k)),.1,-21),-24,{ra=2.05,la=-2.4-.2*sin(t*9),look=-14,lean=6},yap(t,true)) end,D)
N("or a really",function(t,k,u) sh(SY+V(-1.6,5,lerp(-30,-28.4,u)),SY+V(-2,4.8,-20),lerp(38,32,u)) doors(3) bob(SY+V(-2.2,.1,-21),0,{ra=2.05,la=-2.7,lout=20,tilt=6*sin(t*5)},yap(t,true)) dic(SY+V(3.4,.1,-18),20,{look=20},"stern") end,D)
N("who keeps letting",function(t,k,u) SHK=.05 sh(SY+V(lerp(2.6,2.9,u),4.8,lerp(-30,-27.4,u)),SY+V(3,4.7,-20),lerp(39,32,u)) doors(3) dic(SY+V(3,.1,-20),0,{ra=2.7+.25*sin(t*16),la=-2.3,lean=8,tilt=3*sin(t*22)},yap(t)) sol(1,SY+V(8,.1,-15),10,{}) lab("mad","!!",SY+V(5.8,7,-19),1.6,C3(255,80,70)) end,D)
N("this is bob",function(t,k,u) local x=lerp(4,-7,u) local h=.25*math.abs(sin(t*9)) sh(SY+V(lerp(1.4,-3.2,u),4.8,-33),SY+V(lerp(1.2,-4,u),4.6,-20),lerp(44,40,u)) doors(3) bob(SY+V(x,1.2+h,-20),0,{ra=2.05,la=-2.2,rl=.6*sin(t*14),ll=-.6*sin(t*14),tilt=7*sin(t*5)},yap(t,true)) for i=1,2 do local n="sol"..i used[n]=true pose(F[n],SY+V(x+(i==1 and 2.5 or -2.5),.1,-19.4),90,1,t*9,.9,{ra=1.5,la=-1.5}) end dic(SY+V(9,.1,-14),30,{ra=1.6,la=-.4},"stern") end,D)
N("every soldier chips",function(t,k,u) sh(R1+V(lerp(-7,-4,u),5,-22),R1+V(0,3.2,-5),lerp(50,45,u)) F.pile:ScaleTo(lerp(.3,.5,u)) put("pile",CF(R1+V(3.4,.08,-7))) for i=1,12 do local x=-1-(i*2.9)+((t*2.6)%2.9) local n="sol"..i used[n]=true pose(F[n],R1+V(x,0,-6),-90,1,t*8+i,.7,{ra=1.3}) put("bill"..i,F[n]["Right Arm"].CFrame*CF(0,-1.2,0)*A(pi/2,0,0)) end dic(R1+V(7.6,0,-7),50,{ra=1.5,la=-1.5},"smile") end,D)
N("so we have",function(t,k,u) sh(R1+V(lerp(2,.6,u),4.6,-23),R1+V(0,3.6,-7),lerp(47,41,u)) F.pile:ScaleTo(.5) put("pile",CF(R1+V(-2.6,.08,-7))) dic(R1+V(3.2,0,-9.5),14,{ra=1.4,la=-1.5-.15*sin(t*6),look=8},"smile") sol(1,R1+V(-6.6,0,-4),-14) sol(2,R1+V(7,0,-3),14) end,D)
N("that night our",function(t,k,u) sh(SY+V(lerp(-10,-5,u),7,-46),SY+V(0,8,6),lerp(54,46,u)) doors(0) dic(SY+V(2.4,.1,-24),-70,{ra=.3,la=-.3},"stern") gray(SY+V(lerp(-7,-2.4,sm(0,.8,u)),.1,-24),-90,t*6,.6*(1-sm(.7,.85,u)),{},"bored") end,"mid")
N("go to their",function(t,k,u) sh(SY+V(lerp(-.8,-.2,u),5,-35),SY+V(0,4.5,-24),lerp(43,38,u)) doors(0) dic(SY+V(2.2,.1,-24),-38,{ra=.4,la=-1.5,look=-14},yap(t)) gray(SY+V(-2.4,.1,-24),40,0,0,{case=k>.5,la=-.4,look=14}) if k<=.5 then F.scase:ScaleTo(1) put("scase",CF(SY+V(0,2.6,-25.2))*A(0,pi/2,0)) end end,"mid")
N("and do not",function(t,k,u) sh(SY+V(lerp(1.4,2.2,u),4.9,lerp(-31,-28.6,u)),SY+V(2.2,4.8,-24),lerp(36,29,u)) doors(0) dic(SY+V(2.2,.1,-24),-14,{ra=.3,la=-1.9-.15*sin(t*9),lean=6},yap(t)) gray(SY+V(-3.4,.1,-24.6),60,0,0,{case=true}) end,"mid")
N("so what do",function(t,k,u) sh(R1+V(lerp(-2,0,u),4.6,-25),R1+V(0,6.2,-8),lerp(48,41,u)) put("signQ",CF(R1+V(0,9.4+.15*sin(t*5),-6))*A(0,.08*sin(t*4),0)) dic(R1+V(3.9,0,-10),26,{ra=1.4,la=-.2,look=20,nod=16},"smile") sol(1,R1+V(-3.9,0,-10),-26,{la=-1.4,look=-20}) for i=2,5 do sol(i,R1+V((i-3.5)*4.4,0,-2)) end end,D)
N("the top comment gets",function(t,k,u) local g=1-math.min(1,(k/.45)^2) SHK=k>.45 and .35*math.exp(-(k-.45)*6) or 0 sh(R1+V(lerp(5,1,u),5,-33),R1+V(0,6.6,-8),lerp(50,44,u)) put("signC",CF(R1+V(0,9.8+24*g,-8))) dic(R1+V(5,0,-13),16,wave(t,1,true),"happy") for i=1,5 do sol(i,R1+V((i-3)*4-(i==1 and 0 or 0),0,-3),0,wave(t,i)) end sol(6,R1+V(-5,0,-13),-16,wave(t,4,true)) end,D)
N("and comment your",function(t,k,u) sh(R1+V(lerp(-2,1,u),4.8,-21),R1+V(0,4.8,-6),lerp(48,44,u)) for i,x in {"COOK","PILOT","SPY"} do local q=pop(k,.1+i*.28,.35+i*.28) sol(i,R1+V((2-i)*4,0,-7),(2-i)*8,wave(t,i)) if k>.1+i*.28 then lab("j"..i,x,R1+V((2-i)*4,7.8,-7),1.1*q,({C3(255,214,70),C3(110,210,255),C3(255,110,100)})[i]) end end for i=4,8 do sol(i,R1+V((i-6)*4.2,0,-1),0,{ra=2.6}) end end,D)
do local _,Q=tm("nuke really for") local C0=Q+.75
N("sir what is",function(t,k,u) sh(SY+V(lerp(-1.2,.6,u),5,-31.4),SY+V(.6,4.7,-20),lerp(43,33,u)) doors(0) dic(SY+V(2.2,.1,-20),t>Q+.1 and -4 or 20,{ra=.3,la=-.3,nod=t>Q and -6 or 0},t>Q+.2 and "shock" or "stern") sol(1,SY+V(-2.4,.1,-20),-46,{ra=1.4+.15*sin(t*7),look=-16}) end,"mid")
N(C0,function(t,k,u) game.Lighting.ExposureCompensation=.3 SHK=.5*math.exp(-k*1.1)+.08 doors(8*sm(.1,1.6,k)) sh(HO+V(lerp(-10,-4,u),lerp(44,54,u),lerp(-58,-50,u)),HO+V(0,0,-2),lerp(54,60,u)) crackle(k,5.2) for i=1,12 do local s=i%2==0 and 1 or -1 local n="sol"..i used[n]=true pose(F[n],HO+V(s*(5+i*1.1+1.5*k),.6,-24-(i%4)*2.6-7*k),0,1,t*14+i,1,{ra=2.8+.3*sin(t*20+i),la=-2.8}) end end,"mid")
N(C0+2.1,function(t,k,u) game.Lighting.ExposureCompensation=.3 SHK=.12 doors(8) sh(HO+V(lerp(-3,-1.5,u),10,lerp(-47,-43,u)),HO+V(1.6,2,-20),lerp(50,45,u)) crackle(k+2.1,5.2) for i=1,3 do local n="sol"..i used[n]=true pose(F[n],HO+V(-7-i*2.4,.6,-24-i*2-7*k),0,1,t*14+i,1,{ra=2.8,la=-2.8}) end who("Rex",HO+V(lerp(6,5,sm(0,.95,u)),.6,lerp(-33,-25,sm(0,.95,u))),180,t*5,.6,{},"stern") put("gcap",F.Rex.Head.CFrame*CF(0,.72,0)) put("medal",F.Rex.Torso.CFrame*CF(.46,.62,-.54)) end,"mid")
N(C0+4.1,function(t,k,u) game.Lighting.ExposureCompensation=.1 SHK=.04 doors(8) crackle(k+4,5.2) sh(HO+V(3.6,3.4,lerp(-15,-16.2,u)),HO+V(5,4.9,-25),lerp(44,35,u)) dic(HO+V(5,.6,-25),172,{ra=.2,la=-.2,nod=-20},k<.8 and "stern" or "smirk") end,"mid") end
