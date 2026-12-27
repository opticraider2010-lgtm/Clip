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

-------- DAY 4 helpers
local RM=V(25000,302,0) local PN=AB+V(0,.02,-4)
local function catap(p,yaw,sw) local c=CF(p)*A(0,rad(yaw or 0),0) put("cata",c) local a=c*CF(0,4,1)*A(sw,0,0) put("carm",a) return a end
local function splash(o,k,n) if k<0 or k>1.6 then return end for i=1,n or 14 do local a=i*2.4 local v=2.6+i%4*.9 put("spl"..i,CF(o+V(cos(a)*v*k,math.max(-3,(7+i%3*2.4)*k-11*k*k),sin(a)*v*k))) end end
local function bub(p,roll,s,yaw) F.bub:ScaleTo(s or 1) put("bub",CF(p)*A(0,rad(yaw or 0),0)*A(roll or 0,0,0)) end
local function btank(p,yaw,roll,s) s=s or 1 F.tank:ScaleTo(1.15*s) local c=CF(p+V(0,8.5*s,0))*A(0,rad(yaw or 0),0) put("tank",c*CF(0,-4.3*s,0)) bub(p+V(0,8.5*s,0),roll,s,yaw) return c end
local function boom(o,k,s) if k<0 or k>.7 then return end for i=1,8 do local a=i*.785 local r=(1-(1-math.min(1,k/.45))^2)*3.2*(s or 1) F["boom"..i]:ScaleTo(math.max(.05,(1-k/.7)*(s or 1))) put("boom"..i,CF(o+V(cos(a)*r,sin(a)*r,-.4*(i%3)))) end end
local function mail(p,yaw,o,f) who("cit3",p,yaw,0,0,o or {},f or "bored") on("cit3","mcap","Head") on("cit3","mbag","Torso") end
local function rkat(p,yaw,s,b) rk(CF(p+V(0,b or 0,0))*A(0,rad(yaw),0),s or 1.2) end
local function sing(o,s) end
-------- OPTIC DAY 4
local function crowd(o,t,z,n,f,fc) for i=1,n do local c=(i-1)%6 cz(i,o+V((c-2.5)*3.5+(math.floor((i-1)/6)%2)*1.5,0,z+math.floor((i-1)/6)*4),(2.5-c)*4,f and f(i) or wave(t,i),fc or (i%3==0 and "smile" or "happy")) end end
local function train(i,p,t,yaw) local n="cit"..i walk(i,p,yaw or 0,t,"stern",{}) vest(n,i) end
local TB=T0+V(0,0,-7)
N("there's a spy",function(t,k,u) SHK=k<.4 and .12 or .02 sh(T0+V(lerp(1.4,.2,u),4.7,lerp(-19.5,-16.5,u)),T0+V(0,4.3,-5),lerp(44,37,u)) gray(T0+V(1.5,0,-6),-8,0,0,{ra=.4,la=-.4,look=18*sin(t*6),lean=-4},k<.7 and "shock" or "worry") lab("arr","SPY",T0+V(1.5,8+.25*sin(t*8),-6),1.9*pop(k,.05,.3),RED2) rkat(T0+V(-2.1,.05,-6.4),-40+6*sin(t*8),1.2,.12*math.abs(sin(t*9))) for i=1,10 do local c=(i-1)%5 cz(i,T0+V((c-2)*4.2,0,0+math.floor((i-1)/5)*3.6),(2-c)*7,{ra=1.5+.1*sin(t*9+i),la=-.3},i%2==0 and "shock" or "worry") end end,D)
N("and the raccoon can",function(t,k,u) SHK=k>.22 and k<.7 and .2 or 0 local q=sm(.02,.22,k) sh(T0+V(lerp(1,.2,u),4.6,lerp(-15,-12.6,u)),T0+V(0,3.6,-4.4),lerp(40,33,u)) rkat(T0+V(-2.2,.05,-4),-24,1.25,.6*(1-q)) F.xmap:ScaleTo(.5) put("xmap",CF(T0+V(.8,lerp(6.4,3.2,q),-5.4))*A(-.1,.05*sin(t*2),.03*sin(t*3))) lab("pf","PROOF!",T0+V(.6,5.6,-5.4),.9*pop(k,.3,.5),GLD) gray(T0+V(4.4,0,-2.6),30,0,0,{ra=.3,la=-.3,look=24},"worry") crowd(T0,t,2,12,nil,"shock") end,D)
N("i'm just here",function(t,k,u) sh(T0+V(lerp(1.6,.6,u),4.9,lerp(-16,-13.6,u)),T0+V(.4,4.6,-6),lerp(38,31,u)) gray(T0+V(0,0,-6),2,0,0,{ra=1.1+.1*sin(t*6),la=-1.1,rout=40,lout=40,tilt=6},yap(t)) put("wifi",CF(T0+V(2.2,8+.1*sin(t*3),-4))*A(0,-.2,.05)) crowd(T0,t,0,12,function(i) return {ra=.3,la=-.3,look=10*sin(t+i)} end,"bored") end,D)
N("the top comment said",function(t,k,u) sh(T0+V(lerp(2.6,.6,u),5.4,lerp(-27,-23.5,u)),T0+V(0,6.4,-6),45) drop1("cardO4",T0+V(0,8.4,-6),k,t) who("Ava",T0+V(3.6,0,-10.6),20,0,0,{ra=2.2+.1*sin(t*8),la=-.2,look=14,nod=22},"smile") rkat(T0+V(-3.8,.05,-10.4),-30,1.35,.2*math.abs(sin(t*8))) amb(T0,t,2,6) end,D)
N("so grandma built",function(t,k,u) sh(FM+V(lerp(-6,-4,u),lerp(5,6.4,u),lerp(-27,-24,u)),FM+V(-.4,4.2,-3),lerp(52,45,u)) local a=catap(FM+V(-.4,.1,2),160,.42) gma(FM+V(-3.6,0,-9),-24,{ra=2.6+.2*sin(t*8),la=-1.2},"happy") hold("Grandma","shov",.5,true) gray((a*CF(0,.4,9.2)).Position,20,0,0,{still=true,ra=.5,la=-.5,rl=1.5,ll=1.5},"shock") for i=1,4 do cz(i,FM+V(i%2==0 and 5.6 or -5.6,0,2+i*2.4),0,wave(t,i),"happy") end end,D)
N("buckle up sweetie",function(t,k,u) local a=catap(FM+V(0,.1,-4),190,.42) local p=(a*CF(0,.4,9.2)).Position sh(p+V(lerp(3.4,2,u),4.8,-12.6),p+V(-.4,3.1,0),lerp(40,32,u)) gray(p,-6,0,0,{still=true,ra=.5+.1*sin(t*25),la=-.5,rl=1.5,ll=1.5,look=24},"worry") gma(FM+V(-4.6,0,-14.6),-40,{ra=1.9,la=-2.7-.1*sin(t*10),look=-10},yap(t,true)) end,D)
N(select(2,tm("buckle up sweetie"))+.1,function(t,k,u) local q=sm(.02,.2,k) SHK=.22*math.exp(-k*3) local a=catap(FM+V(0,.1,2),0,lerp(.42,-1.15,q)) sh(FM+V(lerp(-6.4,-5,u),5,-22),FM+V(0,lerp(6,12,sm(.15,.7,u)),-3),lerp(54,58,u)) local f=math.max(0,k-.16) local p=q<1 and (a*CF(0,.6,9.4)).Position or FM+V(0,13,-6)+V(0,24*f-13*f*f,-15*f) used.Gray=true gray(p,0,0,0,{still=true,ra=2.8+.3*sin(t*21),la=-2.8+.3*sin(t*23),rl=.7*sin(t*19),ll=-.7*sin(t*19),lean=k*220},"shock") gma(FM+V(5,0,-4),20,{ra=2.8,la=-2.8},"happy") for i=1,6 do cz(i,FM+V((i%2==0 and 6 or -6)+(i%3)*.5,0,3+i*2),0,wave(t,i,true),"happy") end end,D)
N("but i never",function(t,k,u) SHK=.05 local x=lerp(-5,5,u) local y=26+5*sin(u*pi) sh(FM+V(x*.6-1.6,y+1.2,-15),FM+V(x*.8,y+1.4,0),lerp(44,38,u)) gray(FM+V(x,y-3,0),-20,0,0,{still=true,ra=2.6+.5*sin(t*22),la=-2.6+.5*sin(t*20),rl=.8*sin(t*18),ll=-.8*sin(t*18),lean=24,tilt=14*sin(t*5)},yap(t)) end,D)
local PD=FM+V(0,.02,-9)
N("it was a",function(t,k,u) local f=k-.12 SHK=f>0 and .3*math.exp(-f*5) or 0 sh(PD+V(lerp(-2.4,-1,u),lerp(5.4,4.2,u),lerp(-19,-15.5,u)),PD+V(0,2.6,0),lerp(46,39,u)) put("pond",CF(PD)) splash(PD+V(0,.4,0),f,14) local b=f<0 and lerp(14,-1.7,sm(-.12,0,f)) or -1.7+.06*sin(t*3) gray(PD+V(0,b,0),-6,0,0,{still=true,ra=f<.4 and 2.7 or .7,la=f<.4 and -2.7 or -.7,rout=24,lout=24},f<.4 and "shock" or "bored") put("duck",CF(PD+V(-2.2+.3*sin(t),.35+.05*sin(t*4),-1.4))*A(0,-.5+.4*sin(t),0)) for i=1,6 do local s=i%2==0 and 1 or -1 cz(i,PD+V(s*(5.6+i*.5),0,3+i*.7),s*40,{ra=1.5+.1*sin(t*8+i),la=-.4,nod=-14},"happy") end end,D)
N("small pond",function(t,k,u) sh(PD+V(lerp(1.4,.5,u),3.4,lerp(-11,-8.6,u)),PD+V(0,2.4,0),lerp(39,31,u)) put("pond",CF(PD)) gray(PD+V(0,-1.7,0),4,0,0,{still=true,ra=.6,la=-.6,rout=20,lout=20,look=-6},"bored") put("duck",CF(PD+V(.1,3.55,0))*A(0,.2+.3*sin(t*2),.05*sin(t*5))) end,D)
N("the army attacks",function(t,k,u) SHK=.13 sh(R1+V(lerp(-3.4,-1,u),4.4,-20),R1+V(0,4.6,6),lerp(48,42,u)) for q=1,3 do tk(({"tank","tank2","tank3"})[q],R1+V((q-2)*9,.1,(q==2 and 13 or 19)-5*k),1.5) end for i=1,10 do local c=(i-1)%5 soldier(i,R1+V((c-2)*4.6,0,3+math.floor((i-1)/5)*3.6-5*k),t) end end,"gold")
N("we have almost",function(t,k,u) SHK=.03 sh(T0+V(lerp(-6,2,u),lerp(8,13,u),-20),T0+V(0,3,16),lerp(43,49,u)) for i=1,24 do local c=(i-1)%6 walk(i,T0+V((c-2.5)*3.3+(math.floor((i-1)/6)%2)*1.4,0,4+math.floor((i-1)/6)*5.2-4*k),0,t,i%4==0 and "smile" or "happy",i%3~=0 and wave(t,i,i%2==0) or nil) end end,D)
N("and two point",function(t,k,u) SHK=.06 F.pile:ScaleTo(lerp(.8,1.9,sm(0,1.2,k))) put("pile",CF(T0+V(0,.08,0))*A(0,.3,0)) sh(T0+V(lerp(-5,0,u),5,-27),T0+V(0,5.2,-3),lerp(46,40,u)) for i,n in FOUR do local x=({7,-4.4,-7.6,4.2})[i] who(n,T0+V(x,0,i%2==0 and -12 or -8),x>0 and 14 or -14,0,0,{gl=n=="Grandpa",ra=2.7+.25*sin(t*9+i),la=-2.7-.25*cos(t*9+i),up=.9*math.abs(sin(t*6+i))},"happy") end rain(T0+V(0,0,-8),t,40,9,17) amb(T0,t,16,4) end,D)
N("every sub is",function(t,k,u) sh(T0+V(lerp(-3,0,u),4.6,-22),T0+V(0,4.6,-3),lerp(52,46,u)) for i=1,10 do local c=(i-1)%5 local a=.1+i*.11 local q=math.clamp((k-a)/.5,0,1) cz(i,T0+V((c-2)*3.7+(i>5 and 1.6 or 0),q>0 and 7*sin(q*pi)*(q<1 and 1 or 0)-6*(1-math.min(1,q*2.4)) or -14,-7+math.floor((i-1)/5)*3.8),(2-c)*6,q>=1 and wave(t,i,true) or {ra=2.8,la=-2.8,rl=.6,ll=-.4},"happy") end subl(T0+V(0,8.1,-12),"1 SUB","10 PEOPLE",k,1.15) amb(T0,t,14,4) end,D)
N("and ten thousand",function(t,k,u) sh(T0+V(lerp(2,.4,u),4.3,-18),T0+V(0,4.6,-6),lerp(46,40,u)) for i=1,5 do cz(i,T0+V((i-3)*3.4,0,-6.5+math.abs(i-3)),(3-i)*8,{ra=2.5+.3*sin(t*8+i),la=-2.5-.3*cos(t*8+i),nod=20},"happy") end rain(T0+V(0,0,-8),t,40,7,13) lab("s1","+$10,000",T0+V(0,6.7,-12.6),1.05*pop(k,.05,.35),GRN) amb(T0,t,10,5) end,D)
N("so subscribe before",function(t,k,u) sh(T0+V(lerp(-1.4,-.2,u),4.6,-18),T0+V(0,4.6,-7),lerp(44,38,u)) gma(T0+V(1.5,0,-8),8,{ra=1.62+.1*sin(t*9),la=-.4},"happy") rkat(T0+V(-1.7,.05,-8.2),-8,1.15,.3*math.abs(sin(t*8))) lab("s1","SUBSCRIBE",T0+V(0,8.1+.15*sin(t*6),-8),1.6*pop(k,.05,.35),RED2) for i=1,5 do cz(i,T0+V((i-3)*4,0,-2),0,wave(t,i),"happy") end amb(T0,t,12,4) end,D)
N("so we spent",function(t,k,u) sh(AB+V(lerp(3,.8,u),4.4,-20),AB+V(0,3.9,-7),lerp(46,40,u)) F.pile:ScaleTo(lerp(1.5,.4,sm(.1,1,k))) put("pile",CF(AB+V(-3,.08,-6))) gma(AB+V(2.8,0,-9),12,{ra=2.6,la=-1.2-.3*sin(t*9),look=14},"happy") on("Grandma","whis","Torso",1,CF(0,.3,-.75)) for i=1,10 do local q=(k*.8+i*.1)%1 put("bill"..i,CF(AB+V(-3+q*9,1.5+5*sin(q*pi),-6+cos(i*3)*3))*A(t*4+i,i,t*3)) end for i=1,8 do train(i,AB+V((i-4.5)*3.2,0,6),t) end dish(t) end,D)
N("armor training and",function(t,k,u) sh(AB+V(lerp(-7,1,u),4,-20),AB+V(lerp(-1.4,.4,u),4,-3),lerp(50,44,u)) for i=1,20 do local c=(i-1)%5 guard(i,AB+V((c-2)*3.9+(math.floor((i-1)/5)%2)*1.6,0,-5+math.floor((i-1)/5)*3.6),0,{ra=2.4+.12*sin(t*6+i),la=-.3,up=.35*math.max(0,sin(t*9))},i%4==0 and "grit" or "stern") end dish(t) end,D)
N("two hundred new",function(t,k,u) SHK=.05 sh(AB+V(lerp(9,4,u),lerp(3,5,u),-19),AB+V(0,3.8,6),lerp(48,44,u)) for i=1,20 do local c=(i-1)%4 train(i,AB+V((c-1.5)*3.7,0,-3+math.floor((i-1)/4)*4.4-6*k),t*1.5) end gma(AB+V(-9.5,0,-5-2*k),-60,{ra=2.7+.2*sin(t*12),la=-2.2},"stern") on("Grandma","whis","Head",1,CF(0,-.28,-.8)) dish(t) jp("ojet",AB+V(13,0,24),-10) end,D)
N("the raccoon got",function(t,k,u) SHK=.03 local x=lerp(-6,0,sm(0,.6,u)) local h=math.abs(sin(k*6.2)) sh(AB+V(lerp(-1.4,0,u),4,lerp(-20,-15.5,u)),AB+V(lerp(-1,0,u),3.4,-4),lerp(44,37,u)) rk(CF(AB+V(x,.05+1.9*h,-5))*A(0,rad(u<.6 and -70 or 0),.12*sin(t*9)),1.3) for i=1,3 do walk(i,AB+V((i-2)*4.4,0,2.5),0,0,"worry",{lean=14,ra=.5,la=-.5,nod=-12}) vest("cit"..i,i) end lab("tp","TOP SCORE",AB+V(0,7.6,-5),1.25*pop(k,.8,1.05),GLD) dish(t) end,D)
N("then we checked",function(t,k,u) sh(RM+V(lerp(-2,-.8,u),5,-11.4),RM+V(0,4.4,1),lerp(54,48,u)) put("rug4",CF(RM+V(0,.05,-.4))) put("sbed",CF(RM+V(0,0,1.4))*A(0,1.57,0)) who("Dex",RM+V(-5.6,0,-2),-60,0,0,{ra=1.6,la=-.4,look=-24},"worry") who("Ava",RM+V(5.4,0,-2.4),60,0,0,{ra=.4,la=-1.6,look=24},"worry") rkat(RM+V(lerp(-2,.4,u),.05,-5.4),160+24*sin(t*7),1.2,.08*math.abs(sin(t*12))) end,"bunk")
N("and under his",function(t,k,u) SHK=k<.9 and .06 or 0 local q=sm(.1,.95,k) sh(RM+V(lerp(1.2,.3,u),lerp(6.4,8.6,u),-10.8),RM+V(0,lerp(3,.6,u),.6),lerp(52,46,u)) put("rug4",CF(RM+V(0,.05+.3*q,lerp(-.4,-12,q)))*A(-.1*q,0,0)) put("sbed",CF(RM+V(0,0,lerp(1.4,9.2,q)))*A(0,1.57,0)) who("Dex",RM+V(-5,0,lerp(-1.4,4.6,q)),180,0,0,{ra=1.5,la=-1.5,lean=20},"grit") who("Ava",RM+V(5,0,lerp(-1.4,4.6,q)),180,0,0,{ra=1.5,la=-1.5,lean=20},"grit") rkat(RM+V(-4.9,.05,-4),-140,1.1) end,"bunk")
N("there was a",function(t,k,u) sh(RM+V(lerp(-.8,0,u),lerp(12,10.6,u),lerp(-3,-1.6,u)),RM+V(0,-10,.35),lerp(56,50,u)) rkat(RM+V(-4.2,.05,.4),-90,1.05) who("Dex",RM+V(4.6,0,1.4),90,0,0,{lean=20,nod=-20,ra=.5,la=-.5},"shock") put("foot",CF(RM+V(2.1,.06,-4.6))*A(0,-.7,0)) end,"bunk")
N("a really deep",function(t,k,u) sh(RM+V(0,lerp(3,-22,sm(.1,1,u)),lerp(-1.2,-.4,u)),RM+V(0,-74,1),lerp(66,58,u)) put("rock4",CF(RM+V(-.7,lerp(1,-64,u*u),.3))*A(t*5,t*4,0)) end,"bunk")
N("what do we",function(t,k,u) sh(AB+V(lerp(-2,0,u),4.6,-25),AB+V(0,6,-8),lerp(48,41,u)) put("signQ",CF(AB+V(0,9.4+.15*sin(t*5),-6))*A(0,.08*sin(t*4),0)) gma(AB+V(3.9,0,-10),26,{ra=1.4+.2*sin(t*6),la=-.2,look=20,nod=16},"smile") rkat(AB+V(-3.9,.05,-10),-24,1.35,.25*math.abs(sin(t*7))) jp("ojet",AB+V(12,0,12),-14) jp("ojet2",AB+V(-13,0,14),14) dish(t) amb(AB,t,0,5) end,D)
N("the top comment gets",function(t,k,u) local g=1-math.min(1,(k/.45)^2) SHK=k>.45 and .35*math.exp(-(k-.45)*6) or 0 sh(AB+V(lerp(5,1,u),5,-32),AB+V(0,6.6,-8),lerp(50,44,u)) put("signC",CF(AB+V(0,9.8+24*g,-8))) gma(AB+V(5,0,-13),16,wave(t,1,true),"happy") who("Dex",AB+V(-5,0,-13),-16,0,0,wave(t,4,true),"happy") for i=1,5 do cz(i,AB+V((i-3)*4,0,-3),0,wave(t,i),"happy") end jp("ojet2",AB+V(-13,0,14),14) dish(t) conf(AB+V(0,0,-10),t) end,D)
