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
ENV.sunny={15.7,24,3,C3(88,94,116),C3(118,126,150),.3,C3(200,220,244),1.5,C3(255,249,238),.08,.35,.14,.55,C3(70,46,12),.4,C3(150,170,210)}
ENV.gold={17.25,20,2.8,C3(92,80,96),C3(124,106,120),.34,C3(255,206,160),1.9,C3(255,238,218),.1,.45,.14,.5,C3(90,48,8),.8,C3(190,130,120)}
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
local function crackle(k,w) for i=1,26 do local s=i%2==0 and 1 or -1 local n=math.floor((i-1)/2) local g=sm(n*.055,n*.055+.5,k) local x=s*(2.4+n*4.9) local z=3.2*sin(n*2.3+s)+1.4*sin(n*5.1) local m=F["crk"..i] local a=CF(HO+V(x,1.25-(n>4 and .95 or 0),z))*A(0,s*.45*sin(n*3.7+1),0) local wd=math.max(.05,g*w*(1.15-n*.05)) local P=m:GetChildren() for q,pt in P do pt.Size=V(5.6,.3+q*.02,q==1 and wd or wd*.42) end used["crk"..i]=g>0 or nil if g>0 then for q,pt in P do pt.CFrame=a end end
 if g>0 then put("shr"..i,a*CF(0,.15+.5*g,(i%4<2 and 1 or -1)*(wd*.5+.9))*A((i%4<2 and -1 or 1)*.5*g,i,.2*sin(i))) end end end
-------- DAY 3 helpers
local AB,FM,RD,DR=V(19000,302,0),V(22000,302,0),V(20500,302,0),V(23500,302,0) local JB=3.95
local function jp(n,p,yaw,pit,rol) local c=CF(p+V(0,JB,0))*A(0,rad(yaw),0)*A(pit or 0,0,rol or 0) put(n,c) return c end
local function seat(c,b) return (c*CF(0,.3,b and 1.9 or -1.3)).Position end
local function gpil(c,yaw,o,f) gma(seat(c),yaw,o,f) on("Grandma","gogg","Head") on("Grandma","scarf3","Torso",SC.Grandma,CF(0,.95,0)*A(.16*sin(NOW*13),.14*sin(NOW*9),0)) end
local function rk(cf,s) F.raccoon:ScaleTo(s) put("raccoon",cf) F.pot:ScaleTo(s) put("pot",cf*CF(0,2.95*s,-.72*s)) end
local function rback(c,y,tilt) rk(c*CF(-.75,2.45,2.4)*A(0,rad(y or 0),tilt or 0),1.02) end
local function fire(c,t) F.flame:ScaleTo(1+.12*sin(t*47)) put("flame",c*CF(0,0,15.6+.5*sin(t*39))) end
local function puffs(o,t,w,r) for i=1,12 do local q=(t*1.1+i*.083)%1 F["puff"..i]:ScaleTo(.22+.62*q) put("puff"..i,CF(o+V(sin(i*7.7)*w+(i%2==0 and 1 or -1)*q*(r or 4),.4+q*2.4,cos(i*5.1)*w))*A(i,t+i,0)) end end
local function amb(o,t,z0,n,L,f) L=L or 46 for j=1,n do local i=25-j local d=j%2==0 and 1 or -1 local x=((t*3.1+j*9.7)%L-L/2)*d walk(i,o+V(x,0,z0+(j%3)*4.5),d>0 and -90 or 90,t,f or "happy",j%3==0 and {ra=2.7+.3*sin(t*9+j)} or nil) end end
local function dish(t,tl) F.dish:ScaleTo(1.5) put("dish",CF(AB+V(62,54,34))*A(0,t*1.5,0)*A(tl or .45,0,0)) end
local function cons(t,p,off,dot) put("cons",CF(p)) local r=CF(p+V(0,7.2,.05)) if not off then put("sweep",r*A(0,0,-t*2.6)) end if dot then F.rdot:ScaleTo(1+.35*sin(t*9)) put("rdot",r*CF(.3,-1.5,-.12)) end end
local function guard(i,p,yaw,o,f) cz(i,p,yaw,o or {},f or "stern") vest("cit"..i,i) gun("cit"..i,i) end
local function drop1(n,p,k,t,s) local g=1-math.min(1,(k/.4)^2) SHK=k>.4 and .3*math.exp(-(k-.4)*6) or 0 put(n,CF(p+V(0,24*g,0))*A(0,.05*sin(t*2),0)) end
local function subl(p,a,b,k,z) lab("s1",a,p,z*pop(k,0,.25),GLD) lab("s2",b,p-V(0,1.9*z,0),z*.9*pop(k,.2,.45),GRN) end
-------- BOB DAY 3
local function bk2() game.Lighting.ExposureCompensation=.95 end
local function rj(p,yaw,pit,rol,l,r) local c=CF(p+V(0,JB,0))*A(0,rad(yaw),0)*A(pit or 0,0,rol or 0) put("rjet",c) put("rjetL",l or c) put("rjetR",r or c) return c end
local function wdown(p,yaw) return CF(p)*A(0,rad(yaw),0)*A(0,0,.06) end
local function lamps(e) game.Lighting.ExposureCompensation=e end
local function march(o,t,z,n) for i=1,n do local c=(i-1)%5 soldier(i,o+V((c-2)*4+(math.floor((i-1)/5)%2)*1.4,0,z+math.floor((i-1)/5)*4.6),t) end end
local function hail(t,i) return {ra=2.7+.25*sin(t*9+i),la=-2.7-.2*sin(t*8+i),up=.7*math.abs(sin(t*7+i))} end
local function stand(o,t,z,n,fn) for i=1,n do local c=(i-1)%5 sol(i,o+V((c-2)*4+(i>5 and 1.8 or 0),0,z+math.floor((i-1)/5)*3.8),0,fn and fn(i) or {look=10*sin(t*1.4+i)}) end end
local function bald(p,yaw,o,f) bob(p,yaw,o,f) put("bstache",CF(0,-300,0)) end
local function rmo(cf,s,no) rk(cf,s) if not no then F.bstache:ScaleTo(1.5*s) put("bstache",cf*CF(0,2.27*s,-.98*s)) end end
local function sc3(p,z) F.score3:ScaleTo(z or 1) put("score3",CF(p)*A(0,.04*sin(NOW*2),0)) end
local TJ,NM=tm("i didnt touch it"),tm("never mind")
local function jail(t,f) local p=SB+V(0,0,-6.4) put("jail",CF(p)*A(-1.52*(f or 0),0,0)) end
N("breaking news i'm",function(t,k,u) bk2() sh(SB+V(lerp(1.4,.4,u),5,lerp(-17.5,-15,u)),SB+V(0,4.7,-4),lerp(42,36,u)) jail(t) bob(SB+V(0,0,-4.4),0,{ra=2.1,la=-2.3-.15*sin(t*11),lean=7,nod=3*sin(t*9)},yap(t,true)) for i=1,2 do sol(i,SB+V(i==1 and 6.4 or -6.4,0,-9),i==1 and 26 or -26,{ra=2.4,la=-.3,look=i==1 and 20 or -20}) end sol(3,SB+V(3.6,0,5),0,{look=16*sin(t*2)}) end,"bunk")
N("never mind",function(t,k,u) bk2() local f=math.min(1,((k+.05)/.42)^2) SHK=f>=1 and .4*math.exp(-(k-.37)*5) or .03 sh(SB+V(lerp(1.6,.8,u),6.2,-23),SB+V(0,4,-4),lerp(42,36,u)) jail(t,f) bob(SB+V(0,0,-4),0,{ra=2.1,la=f>=1 and -2.7 or -.4,rout=10,tilt=6*sin(t*5)},f<1 and "shock" or "happy") if f>=1 then puffs(SB+V(0,.4,-11),k*1.1,7,5) end for i=1,2 do sol(i,SB+V(i==1 and 7.6 or -7.6,0,-3),i==1 and 40 or -40,{ra=2.7,la=-2.7,look=i==1 and 20 or -20}) end end,"bunk")
N("i'm bob breaks in",function(t,k,u) SHK=.05 local x=lerp(3,-2.5,u) sh(R1+V(lerp(1.4,-1,u),4.6,-18),R1+V(lerp(1.4,-1.2,u),4.4,-5),lerp(45,40,u)) used.Bob=true pose(F.Bob,R1+V(x,0,-6),60,1,t*11,1,{ra=2.05,la=-1.4*sin(t*11)}) bob(R1+V(x,.15*math.abs(sin(t*11)),-6),24,{ra=2.05,la=-1.6-.6*sin(t*11),rl=.7*sin(t*11),ll=.7*sin(t*11),look=-10},yap(t,true)) for i=1,3 do soldier(i,R1+V(x+6+i*2.4,0,-3+i),t*1.5,90) end tk("tank",R1+V(-8,.1,12),1.5,20) end,D)
N("in twentyseven days",function(t,k,u) sh(NR+V(lerp(1,0,u),6.6,-10),NR+V(0,7,4),lerp(46,41,u)) room({nosign=true}) put("vsO",CF(NR+V(3.6,9.6,5.4))*A(0,0,.06*sin(t*5))) put("vsV",CF(NR+V(-3.6,9.6,5.4))*A(0,0,-.06*sin(t*5))) bob(NR+V(0,1.5,2.2),0,{ra=2.05,la=-2.4-.2*sin(t*8),lout=20,look=14*sin(t*3)},yap(t,true)) lab("dd","27 DAYS",NR+V(0,11.9,4),1.5*pop(k,.1,.35),C3(255,214,40)) end,"news")
N("and you pick",function(t,k,u) sh(NR+V(0,6.5,lerp(-8.6,-6.2,u)),NR+V(0,6.7,3),40) room({nosign=true}) bob(NR+V(0,1.5,2.4),0,{ra=2.05,la=-1.6-.08*sin(t*11),le=.05,lean=10},yap(t,true)) lab("yu","YOU!",NR+V(0,9.8,2.6),1.9*pop(k,.05,.3),C3(255,214,40)) end,"news")
N("here's the score",function(t,k,u) sh(NR+V(lerp(2.4,.6,u),6.8,-12.5),NR+V(0,7.6,4),lerp(47,43,u)) room({nosign=true}) sc3(NR+V(0,9.6+9*(1-sm(0,.35,k)),5.4),.56) bob(NR+V(0,1.5,2),0,{ra=2.05,la=-2.8,lout=24,look=10*sin(t*4)},yap(t,true)) end,"news")
N("optic's town has",function(t,k,u) sh(T0+V(lerp(-4,1,u),lerp(5,7.4,u),-20),T0+V(0,3.4,4),lerp(47,43,u)) for i=1,24 do local c=(i-1)%6 cz(i,T0+V((c-2.5)*3.4+(math.floor((i-1)/6)%2)*1.4,0,-2+math.floor((i-1)/6)*4.2),0,wave(t,i,i%2==0),i%4==0 and "smile" or "happy") end bob(T0+V(0,0,-9),0,{ra=2.05,la=-2.6-.2*sin(t*8),look=-12},yap(t,true)) end,D)
N("and two jets",function(t,k,u) SHK=.05 sh(AB+V(lerp(-15,-10,u),5.2,-22),AB+V(1.4,4.4,3),lerp(50,44,u)) dish(t) jp("ojet",AB+V(-2,.06*sin(t*31),lerp(6,1,u)),14) jp("ojet2",AB+V(9.5,0,20),8) gma(AB+V(-9,0,-9),40,wave(t,3,true),"happy") on("Grandma","gogg","Head") amb(AB,t,34,5) end,D)
N("and vyrex's army",function(t,k,u) SHK=.06 sh(DR+V(lerp(4,1,u),4.5,-20),DR+V(0,4,0),lerp(47,42,u)) march(DR,t,1-3*k,10) bob(DR+V(3.4,0,-9),18,{ra=2.05,la=-2.3,look=14},k>1.6 and "worry" or yap(t,true)) end,D)
N("is that a",function(t,k,u) sh(DR+V(lerp(-8,-6,u),4.8,-17),DR+V(.4,4.5,-1),lerp(48,42,u)) rj(DR+V(2,0,5),20) bob(DR+V(-2.6,0,-7),-40,{ra=1.9,la=-1.7-.1*sin(t*7),look=-20,lean=8,tilt=8},yap(t)) sol(1,DR+V(6,0,-4),30,{look=20,ra=2.4}) end,D)
N("do not touch",function(t,k,u) SHK=.08 sh(DR+V(lerp(1.4,.8,u),5,lerp(-14.6,-12.4,u)),DR+V(.4,4.8,-6),lerp(41,34,u)) rj(DR+V(3,0,9),20) dic(DR+V(.4,0,-7),-6,{ra=1.75+.14*sin(t*21),la=-2.5,lean=10},yap(t)) bob(DR+V(-4.8,0,-2),-20,{ra=2.05,la=-1.6,look=-20},"worry") end,D)
N("i didn't touch",function(t,k,u) local f=t-TJ-.72 local r=sm(0,.4,f) SHK=f>.38 and .35*math.exp(-(f-.38)*6) or 0 local p=DR+V(3,0,7) local c0=CF(p+V(0,JB,0))*A(0,rad(20),0) sh(DR+V(lerp(-5,-3.6,u),5,-19),DR+V(.3,4.4,-2),lerp(47,42,u)) rj(p,20,0,-.03*r,nil,c0*CF(-1.6*r,-3.1*r,-r)*A(0,0,-.16*r)) bob(DR+V(-2.4,0,-7.4),f>.1 and -30 or -6,{ra=2.6,la=-2.6,look=f>.1 and -24 or 0,lean=f>.1 and -8 or 0},f>.1 and "shock" or yap(t)) if f>.38 then puffs(p+V(3,0,-3),t,4,5) end end,D)
N("oh come on",function(t,k,u) local p=DR+V(3,0,7) local c0=CF(p+V(0,JB,0))*A(0,rad(20),0) rj(p,20,0,-.03,nil,c0*CF(-1.6,-3.1,-1)*A(0,0,-.16)) sh(DR+V(lerp(1,.2,u),4.9,-15.5),DR+V(-.4,4.6,-6),lerp(43,37,u)) dic(DR+V(1.6,0,-7.4),k>1 and 34 or 0,{ra=2.8+.3*sin(t*14),la=-2.8+.3*sin(t*13),look=k>1 and 16 or 0},yap(t)) bob(DR+V(-2.8,0,-6.6),-16,{ra=2.05,la=-.5,lout=24,tilt=8,look=-14},"smile") end,D)
N("so i went",function(t,k,u) sh(AB+V(lerp(-2,-.4,u),4.8,-17),AB+V(0,4.5,-5),lerp(46,40,u)) bob(AB+V(-1,0,lerp(-4,-7,u)),4,{ra=2.05,la=-1.9-.4*sin(t*8),rl=.5*sin(t*10),ll=.5*sin(t*10)},yap(t,true)) jp("ojet",AB+V(7,0,12),-10) dish(t) amb(AB,t,3,6) end,D)
N("ma'am ma'am ma'am",function(t,k,u) SHK=.12 local x=lerp(16,-13,sm(.08,.95,u)) local c=jp("ojet",AB+V(x,5.2+.4*sin(t*5),1),90,0,.1*sin(t*4)) sh(AB+V(0,5.4,-25),AB+V(0,6,0),lerp(54,49,u)) gpil(c,60,{ra=x<4 and 1.8 or 2.6,la=-2.6},"happy") rback(c,0) fire(c,t) bob(AB+V(lerp(1,-3,u),.3*math.abs(sin(t*10)),-6),x>0 and 60 or -60,{ra=2.6,la=-2.6,look=x>0 and 10 or -10,nod=14,rl=.7*sin(t*13),ll=.7*sin(t*13)},yap(t)) end,D)
N("she took my",function(t,k,u) sh(AB+V(lerp(.8,.1,u),4.8,-13.6),AB+V(0,4.7,-6),lerp(38,30,u)) bald(AB+V(0,0,-6.4),0,{ra=1.9,la=-2.45,le=1.2,lout=-14,nod=-6},k>.9 and "sad" or yap(t)) amb(AB,t,8,5) end,D)
N(tm("she took my")+1.35,function(t,k,u) SHK=.04 local c=jp("ojet",AB+V(.5*sin(t*2),22,8),10,.05,.1*sin(t*3)) sh((c*CF(-4.4,6.6,-9)).Position,(c*CF(-.4,4.4,1.2)).Position,lerp(36,28,u)) gpil(c,14,{ra=2.4,la=-2.7-.2*sin(t*9)},"happy") rmo(c*CF(-.75,2.45,2.4)*A(0,rad(16+8*sin(t*3)),0),1.02) fire(c,t) end,D)
N("now the big",function(t,k,u) lamps(-.1) sh(RD+V(lerp(-1.6,-.4,u),5,-14),RD+V(0,5,-2),lerp(43,37,u)) cons(t,RD+V(0,0,5),false,false) bald(RD+V(0,0,-4.4),0,{ra=2.05,la=-1.9,lean=10,look=16*sin(t*2)},yap(t)) end,"bunk")
N("something is under",function(t,k,u) lamps(-.1) sh(RD+V(lerp(1.4,.6,u),5.6,lerp(-12,-9,u)),RD+V(.6,5.9,1),lerp(40,33,u)) cons(t,RD+V(0,0,5),false,true) bald(RD+V(2.6,0,-1),30,{ra=2,la=-2,look=-26,lean=5},yap(t)) end,"bunk")
N("and i have",function(t,k,u) sh(NR+V(lerp(-1.2,-.2,u),6.4,lerp(-9,-7,u)),NR+V(0,6.6,3),lerp(39,34,u)) room() bald(NR+V(0,1.5,2.4),0,{ra=2.05,la=-2.9,lean=12,tilt=5*sin(t*4)},yap(t,true)) end,"news")
N("it's a giant",function(t,k,u) local g=1-math.min(1,((k)/.4)^2) SHK=k>.4 and .4*math.exp(-(k-.4)*5) or 0 sh(NR+V(lerp(1.6,.4,u),7,-12),NR+V(0,7.4,4),lerp(48,43,u)) room({nosign=true}) F.spud:ScaleTo(.62) put("spud",CF(NR+V(0,10.3+12*g,5))*A(0,.2*sin(t*2),.08*sin(t*5))) bald(NR+V(0,1.5,2),0,{ra=2.05,la=-2.8,lout=28,rout=0,up=.3*math.abs(sin(t*7))},yap(t,true)) end,"news")
N("the raccoon says",function(t,k,u) sh(T0+V(lerp(.5,0,u),3.2,-12.6),T0+V(0,2.9,-5),lerp(37,29,u)) rmo(CF(T0+V(0,.05,-5))*A(0,rad(30*sin(t*5)),0),1.35) amb(T0,t,6,6) end,D)
N("and somebody left",function(t,k,u) sh(NR+V(lerp(1.4,.3,u),6.3,-9.4),NR+V(0,6.1,3),lerp(41,35,u)) room() game.Lighting.ExposureCompensation=-.95+(sin(t*31)>.7 and -.5 or 0) F.note3:ScaleTo(.5) put("note3",CF(NR+V(-.9,6,-.2))*A(-.1,.06*sin(t*3),.05*sin(t*4))) bald(NR+V(0,1.5,2.4),0,{ra=2.05,la=-1.6,lout=-8,nod=-16,look=8},k>.8 and "worry" or yap(t)) end,"news")
N("it says stop",function(t,k,u) sh(NR+V(lerp(.2,0,u),6.4,lerp(-8,-6.2,u)),NR+V(0,6.3,0),lerp(35,29,u)) room({nosign=true}) game.Lighting.ExposureCompensation=-.95 F.note3:ScaleTo(1) put("note3",CF(NR+V(0,6.3,-.4))*A(-.04,.05*sin(t*2),.02*sin(t*3))) bald(NR+V(0,1.5,3),0,{nomic=true,ra=1.5,la=-1.5},"worry") end,"news")
N("i wasn't even",function(t,k,u) sh(T0+V(lerp(-1.6,-.6,u),4,-15),T0+V(0,3.2,-5),lerp(43,37,u)) bald(T0+V(0,-2.6,-5.4),0,{ra=2.05,la=-2.5,tilt=6},yap(t,true)) F.shov:ScaleTo(1) put("shov",CF(T0+V(2.6,1.6,-5.4))*A(0,.4,.2)) for i=1,12 do local a=i*pi/6 F["puff"..i]:ScaleTo(.8) put("shd"..i,CF(T0+V(2*cos(a),.3,-5.4+1.5*sin(a)))*A(i,i,0)) end rmo(CF(T0+V(-3.4,.05,-4.6))*A(0,rad(-40+16*sin(t*6)),0),1.2) amb(T0,t,7,5) end,D)
N("so pick a",function(t,k,u) sh(NR+V(lerp(-1,0,u),6.6,-10.5),NR+V(0,7.2,4),lerp(47,43,u)) room({nosign=true}) put("vsO",CF(NR+V(3.6,9.8,5.4))*A(0,0,.08*sin(t*7))) put("vsV",CF(NR+V(-3.6,9.8,5.4))*A(0,0,-.08*sin(t*7))) bald(NR+V(0,1.5,2.2),0,{ra=2.05,la=-2.6,lout=30},yap(t,true)) end,"news")
N("comment optic or",function(t,k,u) local s=k<1.05 and 1 or -1 sh(NR+V(s*lerp(1.6,2.4,u),7.6,-7.4),NR+V(s*3,8.6,4.6),lerp(43,37,u)) room({nosign=true}) put("vsO",CF(NR+V(3.6,9.6,5))*A(0,0,.08*sin(t*7))) put("vsV",CF(NR+V(-3.6,9.6,5))*A(0,0,-.08*sin(t*7))) bald(NR+V(s*.9,1.5,2.4),-s*20,{ra=s>0 and 2.05 or 2.05,la=-2.5,lout=s*24,look=-s*12},yap(t,true)) end,"news")
N("in my next",function(t,k,u) sh(NR+V(lerp(2,.4,u),6.9,-12),NR+V(0,7.6,4),lerp(46,42,u)) room({nosign=true}) sc3(NR+V(0,9.7,5.4),.56) lab("qq","WHO'S WINNING?",NR+V(0,13.3,5),1.15*pop(k,.5,.8),C3(255,214,40)) bald(NR+V(0,1.5,2),0,{ra=2.05,la=-2.8,lout=22},yap(t,true)) end,"news")
N("so subscribe and",function(t,k,u) sh(NR+V(0,6.4,lerp(-8.6,-6.8,u)),NR+V(0,7,3),lerp(42,38,u)) room({nosign=true}) sc3(NR+V(0,10.6,6),.5) bald(NR+V(0,1.5,2.4),0,{ra=2.05,la=-1-.25*sin(t*10),le=.3,lean=6},yap(t,true)) lab("s1","SUBSCRIBE",NR+V(0,5.1+.05*sin(t*6),.2),.85*pop(k,.05,.35),RED2) end,"news")
N(tm("sorry about everything")-1.7,function(t,k,u) local f=t-tm("sorry about everything")+.55 local q=math.clamp(f/.4,0,1)^2 SHK=f>.4 and .45*math.exp(-(f-.4)*5) or 0 sh(NR+V(lerp(1.4,.4,u),6.8,-12.4),NR+V(0,6.9,3),lerp(46,40,u)) room({nosign=true}) F.score3:ScaleTo(.56) put("score3",CF(NR+V(0,lerp(9.9,5.6,q),lerp(5.4,-1.2,q)))*A(-1.3*q,.1*q,.12*q)) bald(NR+V(f>0 and 3.4*sm(0,.25,f) or 0,1.5,2.4),0,{ra=2.05,la=f>0 and -2.7 or -2.3,tilt=f>0 and -8 or 0,lout=16},f>0 and f<.6 and "shock" or yap(t,true)) if f>.4 then puffs(NR+V(0,4,-2),f,5,4) end end,"news")
