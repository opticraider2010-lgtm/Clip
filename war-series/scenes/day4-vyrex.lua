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
local function btank(p,yaw,roll,s) s=s or 1 F.tank:ScaleTo(1.15*s) local c=CF(p+V(0,8.5*s,0))*A(0,rad(yaw or 0),0) put("tank",c*CF(0,-4.3*s,0)) bub(p+V(0,8.5*s,0),roll,s,(yaw or 0)+35) return c end
local function boom(o,k,s) if k<0 or k>.7 then return end for i=1,8 do local a=i*.785 local r=(1-(1-math.min(1,k/.45))^2)*3.2*(s or 1) F["boom"..i]:ScaleTo(math.max(.05,(1-k/.7)*(s or 1))) put("boom"..i,CF(o+V(cos(a)*r,sin(a)*r,-.4*(i%3)))) end end
local function mail(p,yaw,o,f) who("cit3",p,yaw,0,0,o or {},f or "bored") on("cit3","mcap","Head") on("cit3","mbag","Torso") end
local function rkat(p,yaw,s,b) rk(CF(p+V(0,b or 0,0))*A(0,rad(yaw),0),s or 1.2) end
local function sing(o,s) end
-------- VYREX / BOB DAY 4
local function bk2() game.Lighting.ExposureCompensation=.95 end
local function rj(p,yaw,pit,rol,l,r) local c=CF(p+V(0,JB,0))*A(0,rad(yaw),0)*A(pit or 0,0,rol or 0) put("rjet",c) put("rjetL",l or c) put("rjetR",r or c) return c end
local function lamps(e) game.Lighting.ExposureCompensation=e end
local function march(o,t,z,n) for i=1,n do local c=(i-1)%5 soldier(i,o+V((c-2)*4+(math.floor((i-1)/5)%2)*1.4,0,z+math.floor((i-1)/5)*4.6),t) end end
local function hail(t,i) return {ra=2.7+.25*sin(t*9+i),la=-2.7-.2*sin(t*8+i),up=.7*math.abs(sin(t*7+i))} end
local function stand(o,t,z,n,fn) for i=1,n do local c=(i-1)%5 sol(i,o+V((c-2)*4+(i>5 and 1.8 or 0),0,z+math.floor((i-1)/5)*3.8),0,fn and fn(i) or {look=10*sin(t*1.4+i)}) end end
local function bald(p,yaw,o,f) bob(p,yaw,o,f) put("bstache",CF(0,-300,0)) end
local function rmo(cf,s,no) rk(cf,s) if not no then F.bstache:ScaleTo(1.5*s) put("bstache",cf*CF(0,2.27*s,-.98*s)) end end
local function sc4(p,z) F.score4:ScaleTo(z or 1) put("score4",CF(p)*A(0,.04*sin(NOW*2),0)) end
local function stat(p,q,sq) F.plin:ScaleTo(1) put("plin",CF(p)) put("stat",CF(p+V(0,3.4-3.1*(q or 0),-3.6*(q or 0)))*A(-1.5*(q or 0),0,.1*(q or 0))) end
local function pilot(c,o,f) dic((c*CF(0,1,.4)).Position,0,o,f) end
local DK=SB+V(0,0,-5)
local function desk() F.desk:ScaleTo(.64) put("desk",CF(DK)) end
-------- VYREX DAY 4 (the dictator tells it himself)
local HH=R1+V(0,0,4) local _,E1=tm("oh no no no") local ST0=tm("not my statue")
local function drip(p,t) for i=1,8 do local q=(t*1.4+i*.125)%1 put("spl"..i,CF(p+V(sin(i*7.7)*1.4,4.6-4.4*q,cos(i*5.1)*.9-.4))) F["spl"..i]:ScaleTo(.32) end end
N("i built a",function(t,k,u) SHK=k<.4 and .1 or .02 local c=btank(HH+V(0,.1,0),0,.35*sin(t*1.6),1) sh(R1+V(lerp(-7,-2,u),lerp(3,5,u),lerp(-25,-20,u)),R1+V(0,8,2),lerp(60,54,u)) pilot(c,{ra=2.7+.2*sin(t*11),la=-2.7+.2*sin(t*9)},yap(t,true)) stand(R1,t,14,5,function(i) return hail(t,i) end) for i=6,7 do sol(i,R1+V(i==6 and -11 or 11,0,-3),i==6 and -30 or 30,hail(t,i)) end end,D)
N("that nothing can",function(t,k,u) SHK=.05 sh(R1+V(lerp(1.4,.4,u),lerp(10,10.6,u),lerp(-14,-11.5,u)),R1+V(0,10.8,3),lerp(46,38,u)) local c=btank(HH+V(0,.1,0),0,t*.5,1) pilot(c,{ra=1.7+.2*sin(t*10),la=-2.6,lean=6},yap(t,true)) stand(R1,t,15,10,function(i) return hail(t,i) end) end,D)
N("the top comment said",function(t,k,u) sh(R1+V(lerp(2.6,.6,u),5.4,lerp(-27,-23.5,u)),R1+V(0,6.4,-6),45) drop1("cardV4",R1+V(0,8.4,-6),k,t) dic(R1+V(3.7,0,-10.6),28,{ra=1.4+.2*sin(t*7),la=-.3,look=20,nod=22},yap(t,true)) sol(1,R1+V(-3.8,0,-10.6),-28,{look=-20,ra=2.5}) march(R1,t,10,5) end,D)
N("so i put",function(t,k,u) local q=pop(k,.25,.7) SHK=k>.6 and .2*math.exp(-(k-.6)*5) or 0 sh(R1+V(lerp(-9,-5,u),5.4,-25),R1+V(0,7,3),lerp(56,50,u)) F.tank:ScaleTo(1.15) put("tank",CF(HH+V(0,.2+4*q,0))) if q>.05 then bub(HH+V(0,8.6,0),t*.8,math.max(.05,q),0) end dic(R1+V(4.6,0,-11),24,{ra=2.4,la=-1.2-.3*sin(t*8),look=20},yap(t,true)) for i=1,4 do sol(i,R1+V(({-11,-8,11,13})[i],0,({-2,-6,0,5})[i]),i<3 and -40 or 40,k>.6 and hail(t,i) or {ra=.4}) end end,D)
N("rockets nope",function(t,k,u) local h=.42 SHK=k>h and .25*math.exp(-(k-h)*6) or .02 sh(R1+V(lerp(-6,-4,u),6,-25),R1+V(-2.6,8,2),lerp(56,50,u)) local c=btank(HH,0,t*.4,1) pilot(c,{ra=k>h and 1.6 or .4,la=-.4,re=.2,look=k>h and 0 or -50},yap(t,true)) local p0,p1,p2=HH+V(-34,12,-7),HH+V(-7.6,11,-4),HH+V(-24,30,-10) local a=k<h and p0:Lerp(p1,k/h) or p1:Lerp(p2,math.min(1.5,(k-h)*2.2)) local b=k<h and p1 or p2 put("rkt",CFrame.lookAt(a,b+V(.01,0,0))*A(0,0,k*6)) boom(p1,k-h,.9) stand(R1,t,16,5,function(i) return hail(t,i) end) end,D)
N("cannonballs nope",function(t,k,u) local h=.55 SHK=k>h and .25*math.exp(-(k-h)*6) or .02 sh(R1+V(lerp(6,4,u),6,-25),R1+V(2.6,8,2),lerp(56,50,u)) local c=btank(HH,0,t*.4,1) pilot(c,{ra=.4,la=k>h and -1.6 or -.4,look=k>h and 0 or 50},yap(t,true)) local p0,p1=HH+V(32,16,-9),HH+V(7.4,11,-4) local f=k-h local a=k<h and p0:Lerp(p1,k/h)+V(0,4*sin(k/h*pi),0) or p1+V(16*f,16*f-20*f*f,-9*f) put("cball",CF(a)*A(k*5,k*3,0)) if k>h then puffs(p1-V(0,1,0),k,1.4,2) end stand(R1,t,16,5,function(i) return hail(t,i) end) end,D)
N("it cost me",function(t,k,u) sh(R1+V(lerp(2,.6,u),4.6,-19),R1+V(0,4,-7),lerp(45,39,u)) F.pile:ScaleTo(lerp(1,.24,sm(.1,1.2,k))) put("pile",CF(R1+V(-3,.08,-7))) dic(R1+V(2.5,0,-8.4),14,{ra=2+.2*sin(t*9),la=-1.6,look=18,nod=-6},yap(t,true)) for i=1,12 do local q=(k*.8+i*.09)%1 put("bill"..i,CF(R1+V(-3-q*8,2+4*sin(q*pi),-7+i%3))*A(t*5+i,i,t*3)) end btank(R1+V(3,0,17),0,t*.4,.8) end,D)
N("worth it",function(t,k,u) sh(R1+V(lerp(.6,.1,u),4.8,-13.6),R1+V(0,4.8,-7),lerp(38,30,u)) dic(R1+V(0,0,-7.6),0,{ra=2.7,la=-.5,up=.3*math.abs(sin(t*8))},yap(t,true)) btank(R1+V(-6,0,17),0,t*.4,.8) stand(R1,t,2,5,function(i) return hail(t,i) end) end,D)
N("but i only",function(t,k,u) sh(R1+V(lerp(1.6,.5,u),4.6,-17),R1+V(0,4,-5),lerp(45,39,u)) dic(R1+V(0,0,-8),0,{ra=1.5,la=-1.5,rout=24,lout=24,nod=-6},yap(t)) stand(R1,t,-2,10,function(i) return {ra=.4,la=-.4,tilt=6*sin(t*3+i),look=12*sin(t*2+i)} end) tk("tank2",R1+V(9,.1,10),1.5,-14) end,D)
N("they have almost",function(t,k,u) sh(T0+V(lerp(-4,3,u),lerp(6,10,u),-20),T0+V(0,3,10),lerp(46,54,u)) for i=1,24 do local c=(i-1)%6 cz(i,T0+V((c-2.5)*3.3+(math.floor((i-1)/6)%2)*1.4,0,-3+math.floor((i-1)/6)*4.4),0,wave(t,i,true),i%4==0 and "smile" or "happy") end end,D)
N("every sub is",function(t,k,u) sh(R1+V(lerp(-3,0,u),4.4,-21),R1+V(0,4.6,-3),lerp(50,44,u)) for i=1,10 do local c=(i-1)%5 local a=.1+i*.11 local q=math.clamp((k-a)/.5,0,1) sol(i,R1+V((c-2)*3.8+(i>5 and 1.6 or 0),q>0 and 7*sin(q*pi)*(q<1 and 1 or 0)-6*(1-math.min(1,q*2.4)) or -14,-7+math.floor((i-1)/5)*3.8),(2-c)*6,q>=1 and hail(t,i) or {ra=2.8,la=-2.8,rl=.6,ll=-.4}) end subl(R1+V(0,8.1,-12),"1 SUB","10 SOLDIERS",k,1.1) tk("tank2",R1+V(-9,.1,12),1.5,14) tk("tank3",R1+V(9,.1,12),1.5,-14) end,D)
N("and ten thousand",function(t,k,u) sh(R1+V(lerp(2,.4,u),4.3,-18),R1+V(0,4.6,-6),lerp(44,39,u)) dic(R1+V(0,0,-8),0,{ra=2.6+.3*sin(t*9),la=-2.6-.3*sin(t*9),nod=22},yap(t,true)) for i=1,4 do sol(i,R1+V(({-4,4,-7,7})[i],0,({-5,-5,-2,-2})[i]),0,hail(t,i)) end rain(R1+V(0,0,-8),t,40,7,13) lab("s1","+$10,000",R1+V(0,6.9,-12.6),1.05*pop(k,.05,.35),GRN) end,D)
N("so subscribe and",function(t,k,u) sh(R1+V(lerp(-1,0,u),4.5,-15),R1+V(0,4.7,-7),lerp(42,35,u)) dic(R1+V(0,0,-8),0,{ra=1.62+.1*sin(t*9),la=-.4,re=.05,lean=6},yap(t,true)) lab("s1","SUBSCRIBE",R1+V(0,7.9+.15*sin(t*6),-8),1.6*pop(k,.05,.35),RED2) stand(R1,t,-2,5,function(i) return {ra=2.5,la=-.3} end) tk("tank2",R1+V(-9,.1,10),1.5,14) tk("tank3",R1+V(9,.1,10),1.5,-14) end,D)
N("but sir the",function(t,k,u) sh(R1+V(lerp(-9,-7.4,u),4.4,-19),R1+V(-1.6,5.4,0),lerp(50,44,u)) local c=btank(R1+V(2.4,0,3),0,.1*sin(t*3),1) pilot(c,{ra=.4,la=-.4,look=-26,nod=-10},"bored") sol(1,R1+V(-6.6,0,-8.4),-40,{ra=1.6+.1*sin(t*7),la=-.3,look=-16}) sol(2,R1+V(-10,0,-4),-50,{look=-20,ra=.4}) end,D)
N("so what",function(t,k,u) sh(R1+V(.4,10.6,lerp(-13,-10.6,u)),R1+V(0,10.6,3),lerp(42,33,u)) local c=btank(R1+V(0,0,3),0,.15*k,1) pilot(c,{ra=1.5,la=-1.5,rout=30,lout=30},yap(t)) stand(R1,t,16,5) end,D)
N("oh no oh",function(t,k,u) SHK=.12 local z=lerp(15,-3,u*u) sh(DR+V(lerp(-12,-9,u),5,-26),DR+V(0,8,z),lerp(56,60,u)) local c=btank(DR+V(1.5*sin(t*3),.3*math.abs(sin(t*8)),z),0,-(20-z)/8.5,1) used.Rex=true pose(F.Rex,(c*CF(0,1,.4)).Position,0,1,t*15,1,{}) dic((c*CF(0,1,.4)).Position,0,{still=true,rl=.9*sin(t*17),ll=-.9*sin(t*17),ra=2.7+.4*sin(t*19),la=-2.7+.4*sin(t*18),tilt=12*sin(t*7)},yap(t)) for i=1,4 do local s=i%2==0 and 1 or -1 soldier(i,DR+V(s*(11+i*.8),0,z-6+i*3),t*1.6,s*70) end puffs(DR+V(0,0,z+7),t,4,4) end,D)
N("not my statue",function(t,k,u) local h=.5 local z=lerp(24,2.5,math.min(1,k/h)) local q=k>h and sm(0,.45,k-h) or 0 SHK=k>h and .4*math.exp(-(k-h)*4) or .06 sh(R1+V(lerp(-10,-7,u),5.4,-27),R1+V(0,6.4,-3),lerp(56,51,u)) local c=btank(R1+V(0,0,z+6),0,-z/8.5,1) pilot(c,{still=true,rl=.8*sin(t*17),ll=-.8*sin(t*17),ra=2.7,la=-2.7,tilt=8*sin(t*9)},yap(t)) stat(R1+V(0,0,-6),q) if k>h then puffs(R1+V(0,0,-8),k-h,5,5) end for i=1,2 do local s=i==1 and -1 or 1 sol(i,R1+V(s*9,0,-8),s*50,{ra=2.7,la=-2.7}) end end,D)
N(select(2,tm("not my statue"))+.12,function(t,k,u) sh(R1+V(lerp(-9,-7,u),8.4,-25),R1+V(.6,3,-1),lerp(50,44,u)) stat(R1+V(-1,0,4),1) dic(R1+V(5.2,0,-5),40,{ra=.3,la=-.3,look=26,nod=-14},"sad") sol(1,R1+V(-5.4,0,-6),-20,{look=-22,ra=.4}) sol(2,R1+V(8.6,0,-4),30,{look=20,ra=.4}) btank(R1+V(-3,0,18),0,.2*sin(t),1) puffs(R1+V(0,0,-6),t,5,2) end,D)
N("it works build",function(t,k,u) sh(R1+V(lerp(1,.2,u),4.8,-14.4),R1+V(0,5,-6),lerp(42,34,u)) dic(R1+V(0,0,-7.4),0,{ra=2.7+.25*sin(t*10),la=-2.7-.25*sin(t*9),up=.6*math.abs(sin(t*8))},yap(t,true)) stat(R1+V(6,0,5),1) for i=1,3 do sol(i,R1+V(({-4.6,4.8,-8})[i],0,({-2,-1,2})[i]),0,hail(t,i)) end btank(R1+V(-5,0,19),0,t*.4,1) end,D)
N("sir they kicked",function(t,k,u) bk2() sh(SB+V(lerp(1.6,.6,u),5,lerp(-15.4,-13,u)),SB+V(0,4.6,-4),lerp(42,35,u)) gray(SB+V(0,0,-5.4),0,0,0,{ra=.3,la=-.3,nod=-8,case=true},yap(t)) drip(SB+V(0,0,-5.4),t) put("duck",CF(SB+V(.1,5.42,-5.4))*A(0,.15*sin(t*2),0)) sol(1,SB+V(-5,0,1),-20,{look=-20,ra=.4}) end,"bunk")
N("did you finish",function(t,k,u) bk2() sh(SB+V(lerp(1.4,.3,u),5.2,lerp(-14.5,-12,u)),SB+V(0,4.8,-3),lerp(40,31,u)) desk() dic(DK+V(.2,.5,2.4),0,{ra=1.5,la=-1.5,lean=14,nod=-4},yap(t)) sol(1,DK+V(7,0,4),24,{look=20}) end,"bunk")
N("yes sir i",function(t,k,u) bk2() sh(SB+V(lerp(-1,-.3,u),4.9,lerp(-12.4,-10,u)),SB+V(0,4.8,-4),lerp(37,29,u)) gray(SB+V(0,0,-5.4),4,0,0,{ra=.3,la=-1.3,lean=5},yap(t)) drip(SB+V(0,0,-5.4),t) put("duck",CF(SB+V(.1,5.42,-5.4))*A(0,.5+.15*sin(t*2),0)) end,"bunk")
N("good what should",function(t,k,u) bk2() sh(SB+V(lerp(.4,0,u),5.1,lerp(-11.6,-9.6,u)),SB+V(0,5,-3),lerp(33,27,u)) desk() dic(DK+V(.2,.5,2.4),0,{ra=1.4,la=-1.4,re=.9,le=.9,rout=-14,lout=-14,nod=-6},k<.7 and "smile" or yap(t,true)) end,"bunk")
N("what should we",function(t,k,u) sh(R1+V(lerp(-2,0,u),4.6,-25),R1+V(0,6,-8),lerp(47,40,u)) put("signQ",CF(R1+V(0,9.4+.15*sin(t*5),-6))*A(0,.08*sin(t*4),0)) dic(R1+V(3.9,0,-10),26,{ra=1.4+.2*sin(t*6),la=-.2,look=20,nod=16},yap(t,true)) sol(1,R1+V(-3.9,0,-10),-26,{la=-1.4-.2*sin(t*6),look=-20}) march(R1,t,12-4*k,10) end,D)
N("the top comment gets",function(t,k,u) local g=1-math.min(1,(k/.45)^2) SHK=k>.45 and .35*math.exp(-(k-.45)*6) or 0 sh(R1+V(lerp(5,1,u),5,-32),R1+V(0,6.6,-8),lerp(49,43,u)) put("signC",CF(R1+V(0,9.8+24*g,-8))) dic(R1+V(5,0,-13),16,wave(t,1,true),"happy") for i=1,5 do sol(i,R1+V((i-3)*4,0,-3),0,wave(t,i)) end sol(6,R1+V(-5,0,-13),-16,wave(t,4,true)) conf(R1+V(0,0,-10),t) end,D)
