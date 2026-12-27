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
-------- VYREX DAY 3
local function crackle(k,w) for i=1,26 do local s=i%2==0 and 1 or -1 local n=math.floor((i-1)/2) local g=sm(n*.055,n*.055+.5,k) local function zz(j) return (1.9*sin(j*2.3+s)+.9*sin(j*5.1))*math.min(1,j*.4) end local x0,x1=s*(20+n*5),s*(25+n*5) local z0,z1=zz(n),zz(n+1) local x,z=(x0+x1)/2,(z0+z1)/2 local m=F["crk"..i] local a=CF(HO+V(z,(n<2 and .68 or .22)+n*.004,x))*A(0,math.atan2(-(x1-x0),z1-z0),0) local wd=math.max(.05,g*w*(1.15-n*.05)) local P=m:GetChildren() for _,pt in P do local ne=pt.Material==Enum.Material.Neon pt.Size=V(6.4,.32,ne and wd*.34 or wd) if ne then pt.Color=C3(104,34,190) end end used["crk"..i]=g>0 or nil if g>0 then for _,pt in P do pt.CFrame=a+V(0,pt.Material==Enum.Material.Neon and .16 or 0,0) end end
 if g>0 then put("shr"..i,a*CF(0,.15+.5*g,(i%4<2 and 1 or -1)*(wd*.5+.9))*A((i%4<2 and -1 or 1)*.5*g,i,.2*sin(i))) end end end
-------- VYREX DAY 2
local DK=SB+V(0,0,-5) local BT=DK+V(2,2.36,-.7)
local function desk(pr) F.desk:ScaleTo(.64) put("desk",CF(DK)) F.btnp:ScaleTo(.42) put("btnp",CF(BT)) F.btnr:ScaleTo(.42) put("btnr",CF(BT+V(0,1.44-.23*(pr or 0),0))) end
local function bk2() game.Lighting.ExposureCompensation=.95 end
local function doors(o) put("sdL",CF(HO+V(-o,.9,0))) put("sdR",CF(HO+V(o,.9,0))) end
local function work(t) F.excav:ScaleTo(1) put("excav",CF(SY+V(33,.1,14))*A(0,.8+.5*sin(t*1.3),0)) put("dump",CF(SY+V(-32+2*sin(t*.8),.1,4))*A(0,-.9,0)) end
local function rj(p,yaw,pit,rol,l,r) local c=CF(p+V(0,JB,0))*A(0,rad(yaw),0)*A(pit or 0,0,rol or 0) put("rjet",c) put("rjetL",l or c) put("rjetR",r or c) return c end
local function wdown(p,yaw) return CF(p)*A(0,rad(yaw),0)*A(0,0,.06) end
local function phone(t,ring,up) local p=DK+V(-2.4,2.36,-.9) F.phb:ScaleTo(.8) put("phb",CF(p)*A(0,.2,0)) if not up then F.phs:ScaleTo(.8) put("phs",CF(p+V(0,1.02+(ring and .22*math.abs(sin(t*30)) or 0),0))*A(0,.2,ring and .14*sin(t*34) or 0)) end end
local function ear(n,l) hold(n,"phs",.8,l,A(-1.2,0,pi/2)) end
local function lamps(e) game.Lighting.ExposureCompensation=e end
local function march(o,t,z,n) for i=1,n do local c=(i-1)%5 soldier(i,o+V((c-2)*4+(math.floor((i-1)/5)%2)*1.4,0,z+math.floor((i-1)/5)*4.6),t) end end
local function hail(t,i) return {ra=2.7+.25*sin(t*9+i),la=-2.7-.2*sin(t*8+i),up=.7*math.abs(sin(t*7+i))} end
local function stand(o,t,z,n,fn) for i=1,n do local c=(i-1)%5 sol(i,o+V((c-2)*4+(i>5 and 1.8 or 0),0,z+math.floor((i-1)/5)*3.8),0,fn and fn(i) or {look=10*sin(t*1.4+i)}) end end
local _,DE=tm("out of dirt") local FL=tm("it flew sir") local FO=tm("for four seconds") local _,DL=tm("found a deal")
N("they have how",function(t,k,u) SHK=k<.5 and .1 or .02 sh(R1+V(lerp(1,.2,u),4.9,lerp(-15.4,-12.6,u)),R1+V(0,4.7,-6),lerp(40,34,u)) dic(R1+V(0,.5*math.max(0,sin(math.min(1,k*2.4)*pi)),-6),0,{ra=2.7+.2*sin(t*17),la=-2.7+.2*sin(t*15),lean=5},yap(t)) put("gcap",F.Rex.Head.CFrame*CF(0,.72+1.5*math.max(0,sin(math.clamp(k*1.7,0,1)*pi)),0)*A(0,k*5,.2*sin(t*14))) stand(R1,t,0,5,function(i) return {ra=.4,la=-.4,look=12*sin(t*3+i),nod=-6} end) tk("tank",R1+V(-7,.1,10),1.5,14) tk("tank2",R1+V(8,.1,12),1.5,-14) end,D)
N("we attack in",function(t,k,u) SHK=.12 sh(R1+V(lerp(-5,-1,u),3.4,-22),R1+V(0,5,4),lerp(50,43,u)) for q=1,2 do tk(({"tank","tank2"})[q],R1+V((q*2-3)*7.4,.1,4-4*k),1.6) end march(R1,t,3-4*k,10) end,"gold")
N("and we're outnumbered",function(t,k,u) sh(T0+V(lerp(2,.4,u),lerp(4.2,7.4,sm(.2,1,u)),-19),T0+V(0,3.6,0),lerp(40,54,u)) sol(1,T0+V(0,0,-8.4),0,{ra=.4+.1*sin(t*21),la=-.4-.1*sin(t*21),look=30*sin(t*5)}) for i=1,24 do local c=(i-1)%6 cz(i,T0+V((c-2.5)*3.4+(math.floor((i-1)/6)%2)*1.5,0,-4+math.floor((i-1)/6)*4),0,wave(t,i,i%2==0),i%3==0 and "smile" or "happy") end end,D)
N("yesterday we had",function(t,k,u) sh(R1+V(lerp(4,1.6,u),4.6,-19),R1+V(0,3.6,-5),lerp(44,39,u)) dic(R1+V(3.6,0,-9),20,{ra=.4,la=-1.5-.15*sin(t*6),look=16},"stern") stand(R1,t,-4,5,function(i) return {ra=1.2+.2*sin(t*4+i),la=-.3,look=12*sin(t*1.6+i)} end) tk("tank",R1+V(-8,.1,9),1.5,20) end,D)
N("now we have",function(t,k,u) SHK=.06 sh(R1+V(lerp(-6,2,u),lerp(9,12,u),-20),R1+V(0,3,12),lerp(46,52,u)) march(R1,t,3-4*k,10) for q=1,3 do tk(({"tank","tank2","tank3"})[q],R1+V((q-2)*8.4,.1,17-4*k),1.5) end end,D)
N("and three hundred",function(t,k,u) SHK=.05 F.pile:ScaleTo(lerp(.5,1.2,sm(0,1.6,k))) put("pile",CF(R1+V(0,.08,-3))*A(0,.3,0)) sh(R1+V(lerp(-5,-1,u),4.8,-24),R1+V(0,4.6,-5),lerp(47,41,u)) dic(R1+V(4.4,0,-9.6),16,hail(t,1),"happy") for i=1,4 do sol(i,R1+V(({-5,-8.4,8.4,-2.4})[i],0,({-9,-4,-3,3})[i]),0,hail(t,i)) end rain(R1+V(0,0,-8),t,36,8,15) end,D)
N("they have three",function(t,k,u) sh(T0+V(lerp(-4,3,u),lerp(6,10,u),-20),T0+V(0,3,10),lerp(46,54,u)) for i=1,24 do local c=(i-1)%6 cz(i,T0+V((c-2.5)*3.3+(math.floor((i-1)/6)%2)*1.4,0,-3+math.floor((i-1)/6)*4.4),0,wave(t,i,true),i%4==0 and "smile" or "happy") end end,D)
N("so we really",function(t,k,u) sh(R1+V(lerp(.8,.1,u),4.2,-14.4),R1+V(0,3.9,-6.6),lerp(42,34,u)) dic(R1+V(0,0,-7),0,{sq=.9,ra=1.5+.12*sin(t*13),la=-1.5+.12*sin(t*13),rout=-22,lout=-22,re=.8,le=.8,nod=-8,tilt=6*sin(t*4)},"sad") stand(R1,t,-1,5,function(i) return {ra=1.5,la=-1.5,rout=-18,lout=-18,tilt=6*sin(t*4+i)} end) tk("tank",R1+V(-8,.1,9),1.5,20) end,D)
N("every sub is",function(t,k,u) sh(R1+V(lerp(-3,0,u),4.4,-21),R1+V(0,4.6,-3),lerp(50,44,u)) for i=1,10 do local c=(i-1)%5 local a=.1+i*.11 local q=math.clamp((k-a)/.5,0,1) sol(i,R1+V((c-2)*3.8+(i>5 and 1.6 or 0),q>0 and 7*sin(q*pi)*(q<1 and 1 or 0)-6*(1-math.min(1,q*2.4)) or -14,-7+math.floor((i-1)/5)*3.8),(2-c)*6,q>=1 and hail(t,i) or {ra=2.8,la=-2.8,rl=.6,ll=-.4}) end subl(R1+V(0,8.1,-12),"1 SUB","10 SOLDIERS",k,1.1) tk("tank",R1+V(-9,.1,12),1.5,14) tk("tank2",R1+V(9,.1,12),1.5,-14) end,D)
N("and ten thousand",function(t,k,u) sh(R1+V(lerp(2,.4,u),4.3,-18),R1+V(0,4.6,-6),lerp(44,39,u)) dic(R1+V(0,0,-8),0,{ra=2.6+.3*sin(t*9),la=-2.6-.3*sin(t*9),nod=22},"happy") for i=1,4 do sol(i,R1+V(({-4,4,-7,7})[i],0,({-5,-5,-2,-2})[i]),0,hail(t,i)) end rain(R1+V(0,0,-8),t,40,7,13) lab("s1","+$10,000",R1+V(0,6.9,-12.6),1.05*pop(k,.05,.35),GRN) end,D)
N("so subscribe and",function(t,k,u) sh(R1+V(lerp(-1,0,u),4.5,-15),R1+V(0,4.7,-7),lerp(42,35,u)) dic(R1+V(0,0,-8),0,{ra=1.62+.1*sin(t*9),la=-.4,re=.05,lean=6},"smile") lab("s1","SUBSCRIBE",R1+V(0,7.9+.15*sin(t*6),-8),1.6*pop(k,.05,.35),RED2) stand(R1,t,-2,5,function(i) return {ra=2.5,la=-.3} end) tk("tank",R1+V(-9,.1,10),1.5,14) tk("tank2",R1+V(9,.1,10),1.5,-14) end,D)
N("the top comment said",function(t,k,u) sh(R1+V(lerp(2.6,.6,u),5.4,lerp(-27,-23.5,u)),R1+V(0,6.4,-6),45) drop1("cardV3",R1+V(0,8.4,-6),k,t) dic(R1+V(3.7,0,-10.6),28,{ra=1.4+.2*sin(t*7),la=-.3,look=20,nod=22},"smile") sol(1,R1+V(-3.8,0,-10.6),-28,{look=-20,ra=2.5}) march(R1,t,10,5) end,D)
N("with a b2",function(t,k,u) sh(R1+V(lerp(3,1,u),5.6,-26),R1+V(0,6.8,-6),lerp(46,42,u)) put("b2post",CF(R1+V(0,8.2,-5))*A(0,.06*sin(t*2),0)) dic(R1+V(4,0,-10.4),k>1 and 0 or 34,{ra=2.7+.2*sin(t*9),la=-1.4,look=k>1 and 0 or 20,nod=k>1 and 0 or 22},k>.9 and "shock" or "happy") for i=1,2 do sol(i,R1+V(i==1 and -4.4 or -7.6,0,-10.4+i),-24,{look=-20,ra=2.4,la=-.3}) end end,D)
N("that costs about",function(t,k,u) sh(R1+V(lerp(1,0,u),4.6,-16),R1+V(0,4.6,-6),lerp(41,35,u)) local q=sm(1.1,1.7,k) dic(R1+V(0,0,-7.4),0,{ra=.4+2*q,la=-.4-2*q,lean=-14*q,tilt=9*q*sin(t*8)},k>.5 and "shock" or "worry") lab("bil","$2,000,000,000",R1+V(0,7.2,-8),1.15*pop(k,.5,.8),RED2) sol(1,R1+V(-4,0,-4),-18,{look=-20,ra=.4}) sol(2,R1+V(4,0,-4),18,{look=20,ra=.4}) put("b2post",CF(R1+V(0,8.4,2))) end,D)
N("relax i found",function(t,k,u) sh(DR+V(lerp(-2,-.6,u),4.6,-20),DR+V(0,4.8,-6),lerp(46,40,u)) dic(DR+V(2.4,0,-10),10,{ra=2+.3*sin(t*6),la=-2,rout=30,lout=30,tilt=5},yap(t,true)) put("curL",CF(DR+V(0,0,-3))) put("curR",CF(DR+V(0,0,-3))) for i=1,3 do sol(i,DR+V(-3-i*2.2,0,-10+i),-34,{look=-14,ra=2.6+.2*sin(t*8+i),la=-2.6}) end end,D)
N(DL+.12,function(t,k,u) local o=sm(.05,.7,k) sh(DR+V(lerp(-9,-11,u),4.4,-24),DR+V(.6,4.4,1),lerp(52,47,u)) rj(DR+V(0,0,4),18) F.curL:ScaleTo(1) put("curL",CF(DR+V(-14*o,0,-9))) put("curR",CF(DR+V(14*o,0,-9))) puffs(DR+V(0,0,-4),t,7,2) end,D)
N("where's the rest",function(t,k,u) sh(DR+V(lerp(-1,-.3,u),4.8,-15.5),DR+V(0,4.7,-7),lerp(43,36,u)) dic(DR+V(0,0,-8.4),0,{ra=1.7+.2*sin(t*8),la=-1.7,rout=26,lout=26,look=34*sin(t*3.2)},yap(t)) rj(DR+V(3,0,8),24) sol(1,DR+V(-4.6,0,-4.4),-20,{look=-22,ra=.4}) sol(2,DR+V(5,0,-5),20,{look=22,ra=.4}) end,D)
N("that is the",function(t,k,u) sh(DR+V(lerp(1.4,.7,u),4.5,-14.6),DR+V(0,4.5,-7),lerp(42,36,u)) sol(1,DR+V(-1.9,0,-8),-26,{ra=1.6+.1*sin(t*7),la=-.3,look=-18,nod=4*sin(t*9)}) dic(DR+V(2.4,0,-7.6),k>1 and 0 or 34,{ra=.3,la=-.3,look=k>1 and 0 or 14},k>1 and "bored" or "worry") rj(DR+V(-2,0,9),-26) end,D)
N("one very old",function(t,k,u) sh(DR+V(lerp(-13,-5,u),lerp(3,5.4,u),lerp(-17,-21,u)),DR+V(0,4.6,0),lerp(48,43,u)) local c=rj(DR+V(0,0,3),12,0,.02*sin(t*3)) for i=1,3 do sol(i,DR+V(({7,-7.4,9})[i],0,({-5,2,3})[i]),({50,-60,60})[i],{ra=1.5+.5*sin(t*8+i),la=-.3}) end end,D)
N("two hundred thousand",function(t,k,u) sh(DR+V(lerp(2,.6,u),4.6,-17),DR+V(0,4,-7),lerp(43,37,u)) F.pile:ScaleTo(lerp(.62,.2,sm(.1,1.1,k))) put("pile",CF(DR+V(-2.6,.08,-8))) dic(DR+V(2.5,0,-8.4),14,{ra=1.3,la=-1.6,look=18,nod=-10},"worry") for i=1,10 do local q=(k*.8+i*.1)%1 put("bill"..i,CF(DR+V(-2.6-q*7,2+3*sin(q*pi),-8+i%3))*A(t*5+i,i,t*3)) end rj(DR+V(-3,0,9),20) end,D)
N("then we built",function(t,k,u) SHK=.05 sh(DR+V(lerp(-8,-1,u),lerp(12,8,u),-25),DR+V(0,1.6,14),lerp(52,47,u)) for i=1,8 do local s=i%2==0 and 1 or -1 sol(i,DR+V(s*(3+(i%4)*1.8),0,-6+i*3.4),s*70,{ra=1.5+.8*sin(t*8+i),la=-1.2-.6*sin(t*8+i),lean=16,sq=.3}) end puffs(DR+V(0,0,4),t,8,4) put("strk",CF(DR+V(lerp(-12,-9,u),.05+.05*math.abs(sin(t*21)),lerp(34,20,u)))) end,D)
N("out of dirt",function(t,k,u) sh(DR+V(lerp(-1.4,-.4,u),2.8,-15),DR+V(0,3.6,-6),lerp(44,37,u)) dic(DR+V(0,0,-7.4),0,{ra=2,la=-2,rout=34,lout=34,tilt=4,nod=k>.8 and -18 or 0},k>.8 and "worry" or "smile") sol(1,DR+V(-4.4,0,-3),-12,{ra=1.4,la=-1.2,nod=-20}) sol(2,DR+V(4.4,0,-3),12,{ra=1.4,la=-1.2,nod=-20}) puffs(DR+V(0,0,-5),t,6,2) end,D)
N(DE+.08,function(t,k,u) SHK=.08 local h=2.6*math.max(0,sin(math.clamp((u-.42)/.45,0,1)*pi)) local z=lerp(14,-3,u) sh(DR+V(lerp(-15,-13,u),4,lerp(-14,-20,u)),DR+V(1,4.4+h*.4,z-1),lerp(48,44,u)) local c=rj(DR+V(1,h,z),6,.1*h/2.6-.02,.03*sin(t*16)) for i=1,6 do local s=i%2==0 and 1 or -1 soldier(i,DR+V(1+s*(3.4+(i%3)*.5),0,math.min(z+5+math.floor((i-1)/2)*3.2,lerp(20,8,u)+math.floor((i-1)/2)*3)),t*1.5) end puffs(DR+V(1,0,z+9),t,3,4) end,D)
N("it flew sir",function(t,k,u) sh(DR+V(lerp(-2.6,-1.6,u),4.6,-17),DR+V(-.2,4.3,-6),lerp(46,40,u)) local f=t-FO-.25 local p=DR+V(5,0,9) local c0=CF(p+V(0,JB,0))*A(0,rad(24),0) local r=sm(0,.42,f) SHK=f>.4 and .3*math.exp(-(f-.4)*7) or 0 rj(p,24,0,-.03*r,nil,c0*CF(-1.6*r,-3.1*r,-1*r)*A(0,0,-.16*r)) sol(1,DR+V(-1.8,0,-8.6),f>.1 and -30 or -8,{ra=2.7+.3*sin(t*12),la=-2.7-.3*sin(t*12),up=.7*math.abs(sin(t*8)),look=f>.1 and -16 or 0}) sol(2,DR+V(-6,0,-3),-20,hail(t,2)) if f>.4 then puffs(p+V(3,0,-2),t,4,4) end end,D)
N("i'm calling that",function(t,k,u) sh(DR+V(lerp(1.2,.3,u),4.6,-15),DR+V(0,4.6,-7),lerp(42,36,u)) dic(DR+V(0,0,-8.2),0,{ra=2.1+.2*sin(t*10),la=-2.8-.2*sin(t*9),re=.6,up=.4*math.abs(sin(t*7))},yap(t,true)) local p=DR+V(4,0,8) local c0=CF(p+V(0,JB,0))*A(0,rad(24),0) rj(p,24,0,-.03,nil,c0*CF(-1.6,-3.1,-1)*A(0,0,-.16)) for i=1,4 do sol(i,DR+V(({-4,4.6,-7,7.4})[i],0,({-4,-4,-1,-1})[i]),0,hail(t,i)) end conf(DR+V(0,0,-10),t) end,D)
N("so now we",function(t,k,u) sh(R1+V(lerp(2.4,.6,u),4.5,-19),R1+V(0,3.8,-7),lerp(44,38,u)) F.pile:ScaleTo(.36) put("pile",CF(R1+V(-2.8,.08,-8))) dic(R1+V(2.6,0,-9),16,{ra=1.4,la=-1.6-.2*sin(t*6),look=16,nod=-10},"worry") march(R1,t,14-4*k,5) for i=1,6 do local q=(k*.6+i*.16)%1 put("bill"..i,CF(R1+V(-2.8+sin(i*3)*q*5,1+q*7,-8+cos(i*3)*q*3))*A(t*4+i,i,t*3)) end end,D)
N("that night the",function(t,k,u) SHK=.03 sh(HO+V(lerp(-9,-3,u),lerp(24,19,u),lerp(-30,-24,u)),HO+V(0,0,0),lerp(56,50,u)) doors(0) crackle(lerp(.6,1.4,u),2.6) lamps(.1+.25*sin(t*3)) sol(1,HO+V(11,.6,-25),-150,{ra=.3,la=-.3,look=20*sin(t*2)}) end,"mid")
N("the phone rang",function(t,k,u) bk2() SHK=.03 sh(SB+V(lerp(-2.6,-2.2,u),5,lerp(-14,-11.4,u)),SB+V(-2.1,3.2,-5.6),lerp(40,32,u)) desk() phone(t,true) dic(DK+V(1.6,.5,2.6),24,{ra=.6,la=-.4,look=20},"shock") end,"bunk")
N("it was the",function(t,k,u) lamps(-.05) sh(RD+V(lerp(-1.6,-.6,u),4.8,-13.4),RD+V(0,4.7,-3),lerp(42,34,u)) cons(t,RD+V(0,0,5),false,true) gray(RD+V(0,0,-4),6,0,0,{ra=2.5,re=1.1,rout=-6,la=-.3,look=26*sin(t*2.4),case=true},"bored") ear("Gray") end,"bunk")
N("sir they have",function(t,k,u) lamps(-.05) sh(RD+V(lerp(1.4,.8,u),4.9,-11.4),RD+V(0,4.9,-4),lerp(38,30,u)) cons(t,RD+V(0,0,5),false,true) gray(RD+V(0,0,-4),-8,0,0,{ra=2.5,re=1.1,rout=-6,la=-1.2-.15*sin(t*4),lean=5},yap(t)) ear("Gray") end,"bunk")
N("then make sure",function(t,k,u) bk2() sh(SB+V(lerp(1.4,.4,u),5.2,lerp(-15,-12.6,u)),SB+V(0,4.7,-3),lerp(40,32,u)) desk() phone(t,false,true) dic(DK+V(.4,.5,2.4),0,{ra=2.5,re=1.1,rout=-6,la=-1.9-.25*sin(t*9),lean=9},yap(t)) ear("Rex") sol(1,DK+V(7,0,4),24,{look=20}) end,"bunk")
N("and our youngest",function(t,k,u) bk2() sh(SB+V(lerp(-2.4,-.8,u),4.6,-16),SB+V(0,3.6,-5),lerp(44,37,u)) local q=sm(.9,1.6,k) sol(1,SB+V(0,0,-5.4),lerp(-40,-4,q),{ra=lerp(.5+.6*sin(t*9),1.5,q),la=-lerp(.5+.6*sin(t*9),1.5,q),lean=lerp(26,4,q),nod=-18,re=.4,le=.4}) F.photo3:ScaleTo(.36) put("photo3",q>.05 and CF(SB+V(0,lerp(1,3.4,q),-7.1))*A(.3,pi*(1-q),0) or CF(SB+V(2.2,.2,-7))*A(1.4,0,0)) for i=1,3 do F["crate"..i]:ScaleTo(1) put("crate"..i,CF(SB+V(4.4+i*1.6,.7,-6+i*2))*A(0,i,0)) end puffs(SB+V(1,0,-6),t,3,1) end,"bunk")
N("it's our dictator",function(t,k,u) bk2() sh(SB+V(lerp(.5,0,u),4.6,lerp(-15.4,-11.6,u)),SB+V(0,4.4,-6),lerp(36,29,u)) F.photo3:ScaleTo(.95) put("photo3",CF(SB+V(0,4.5,-6))*A(0,.06*sin(t*2),.03*sin(t*2.6))) sol(1,SB+V(0,0,-3.4),0,{ra=1.5,la=-1.5}) end,"bunk")
N("sir you used",function(t,k,u) bk2() sh(SB+V(lerp(-1.6,-.6,u),4.9,-15.4),SB+V(-.2,4.4,-4),lerp(44,37,u)) desk() sol(1,DK+V(-3.9,0,-2.4),-60,{ra=1.7+.08*sin(t*6),la=-.3,re=.3,look=-24}) F.photo3:ScaleTo(.36) put("photo3",F.sol1["Right Arm"].CFrame*CF(0,-1.5,-.1)*A(-pi/2,0,0)*A(0,.3,0)) dic(DK+V(1,.5,2.4),k>.7 and 34 or -10,{ra=.4,la=-.4,look=k>.7 and 20 or 0},k>.7 and "shock" or "bored") end,"bunk")
N("go to bed",function(t,k,u) bk2() SHK=k<.9 and .14 or 0 sh(SB+V(lerp(.8,.2,u),5,lerp(-13,-10.4,u)),SB+V(.2,4.9,-3),lerp(38,30,u)) desk() phone(t,false) dic(DK+V(.4,.5,2.4),0,{ra=1.7+.1*sin(t*24),la=-2.6,lean=13},yap(t)) end,"bunk")
N("what do we",function(t,k,u) sh(R1+V(lerp(-2,0,u),4.6,-25),R1+V(0,6,-8),lerp(47,40,u)) put("signQ",CF(R1+V(0,9.4+.15*sin(t*5),-6))*A(0,.08*sin(t*4),0)) dic(R1+V(3.9,0,-10),26,{ra=1.4+.2*sin(t*6),la=-.2,look=20,nod=16},"smile") sol(1,R1+V(-3.9,0,-10),-26,{la=-1.4-.2*sin(t*6),look=-20}) march(R1,t,12-4*k,10) end,D)
N("the top comment gets",function(t,k,u) local g=1-math.min(1,(k/.45)^2) SHK=k>.45 and .35*math.exp(-(k-.45)*6) or 0 sh(R1+V(lerp(5,1,u),5,-32),R1+V(0,6.6,-8),lerp(49,43,u)) put("signC",CF(R1+V(0,9.8+24*g,-8))) dic(R1+V(5,0,-13),16,wave(t,1,true),"happy") for i=1,5 do sol(i,R1+V((i-3)*4,0,-3),0,wave(t,i)) end sol(6,R1+V(-5,0,-13),-16,wave(t,4,true)) conf(R1+V(0,0,-10),t) end,D)
N("and send this",function(t,k,u) SHK=.05 local z=lerp(12,1,u) sh(DR+V(lerp(-13,-9,u),lerp(3.4,5,u),lerp(-20,-23,u)),DR+V(1,4.4,z-2),lerp(50,44,u)) local c=rj(DR+V(1,.05*math.abs(sin(t*15)),z),8,0,.02*sin(t*11)) dic((c*CF(0,.3,-1.3)).Position,8,{ra=2.7+.3*sin(t*9),la=-1.4},"happy") for i=1,6 do local s=i%2==0 and 1 or -1 soldier(i,DR+V(1+s*(3.4+(i%3)*.4),0,z+5+math.floor((i-1)/2)*3.2),t) end puffs(DR+V(1,0,z+8),t,4,4) end,"gold")
