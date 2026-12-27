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
-------- BOB DAY 4
local PD=FM+V(0,.02,-3) local SF,SFE=tm("im sure its perfectly safe") local NM=tm("not me not me")
N("breaking news a",function(t,k,u) SHK=k<.4 and .1 or .02 sh(FM+V(lerp(2.4,.6,u),4.6,lerp(-19,-16.5,u)),FM+V(0,4.6,-5),lerp(46,40,u)) bald(FM+V(-1.6,0,-8.6),-6,{ra=2.1,la=-2.3-.15*sin(t*11),lean=7,nod=3*sin(t*9)},yap(t,true)) put("pond",CF(PD+V(2.6,0,0))) for i=1,5 do cz(i,FM+V((i-3)*5+(i>2 and 4 or -2),0,3),(3-i)*14,{ra=2.6,la=-.4,nod=20},"shock") end end,D)
N("a man just",function(t,k,u) local f=k-.75 SHK=f>0 and .35*math.exp(-f*5) or 0 sh(FM+V(lerp(-1.6,.6,u),4.8,-18),FM+V(.6,lerp(5.6,4,u),-5),lerp(50,42,u)) local p=PD+V(2.6,0,0) put("pond",CF(p)) splash(p+V(0,.4,0),f) gray(p+V(0,f<0 and lerp(18,-1.7,sm(-.3,0,f)) or -1.7,0),-10,0,0,{still=true,ra=f<.3 and 2.7 or .6,la=f<.3 and -2.7 or -.6,rl=f<0 and .6*sin(t*18) or 0},f<.3 and "shock" or "bored") bald(FM+V(-2.6,0,-8.6),f>0 and -30 or -8,{ra=2.05,la=f>0 and -2.7 or -1.8,look=f>0 and -20 or 0},f>0 and "shock" or yap(t,true)) end,D)
N("i'm bob breaks in",function(t,k,u) sh(NR+V(lerp(1.4,.2,u),6.6,-10),NR+V(0,6.9,4),lerp(45,39,u)) room() bald(NR+V(0,1.5,2.2),0,{ra=2.05,la=-2.4-.2*sin(t*8),lout=20,look=8*sin(t*3)},yap(t,true)) end,"news")
N("in twentysix days",function(t,k,u) sh(NR+V(lerp(1,0,u),6.6,-10),NR+V(0,7,4),lerp(46,41,u)) room({nosign=true}) put("vsO",CF(NR+V(3.6,9.6,5.4))*A(0,0,.06*sin(t*5))) put("vsV",CF(NR+V(-3.6,9.6,5.4))*A(0,0,-.06*sin(t*5))) bald(NR+V(0,1.5,2.2),0,{ra=2.05,la=-2.4-.2*sin(t*8),lout=20,look=14*sin(t*3)},yap(t,true)) lab("dd","26 DAYS",NR+V(0,11.9,4),1.5*pop(k,.1,.35),C3(255,214,40)) end,"news")
N("and you pick",function(t,k,u) sh(NR+V(0,6.5,lerp(-8.6,-6.2,u)),NR+V(0,6.7,3),40) room({nosign=true}) bald(NR+V(0,1.5,2.4),0,{ra=2.05,la=-1.6-.08*sin(t*11),le=.05,lean=10},yap(t,true)) lab("yu","YOU!",NR+V(0,9.8,2.6),1.9*pop(k,.05,.3),C3(255,214,40)) end,"news")
N("here's the score",function(t,k,u) sh(NR+V(lerp(2.4,.6,u),6.8,-12.5),NR+V(0,7.6,4),lerp(47,43,u)) room({nosign=true}) sc4(NR+V(0,9.6+9*(1-sm(0,.35,k)),5.4),.56) bald(NR+V(0,1.5,2),0,{ra=2.05,la=-2.8,lout=24,look=10*sin(t*4)},yap(t,true)) end,"news")
N("optic's town has",function(t,k,u) sh(T0+V(lerp(-4,1,u),lerp(5,7.4,u),-20),T0+V(0,3.4,4),lerp(47,43,u)) for i=1,24 do local c=(i-1)%6 cz(i,T0+V((c-2.5)*3.4+(math.floor((i-1)/6)%2)*1.4,0,-2+math.floor((i-1)/6)*4.2),0,wave(t,i,i%2==0),i%4==0 and "smile" or "happy") end bald(T0+V(0,0,-9),0,{ra=2.05,la=-2.6-.2*sin(t*8),look=-12},yap(t,true)) end,D)
N("and vyrex has",function(t,k,u) sh(DR+V(lerp(4,1,u),4.6,-21),DR+V(0,6,0),lerp(52,46,u)) local c=btank(DR+V(-2.6,0,12),0,.2*sin(t*2),1) pilot(c,{ra=2.7,la=-2.7},"happy") bald(DR+V(3.4,0,-9),k>1.1 and 34 or 14,{ra=2.05,la=-2.3,look=k>1.1 and 20 or 10,tilt=5},k>1.1 and k<1.7 and "worry" or yap(t,true)) for i=1,4 do sol(i,DR+V(({-13,-10,10,13})[i],0,4+i),0,hail(t,i)) end end,D)
N(SF,function(t,k,u) local z=lerp(34,14,u*u) SHK=.04+.1*u sh(DR+V(lerp(-2,-.6,u),4.8,-17),DR+V(0,5,-3),lerp(46,42,u)) local c=btank(DR+V(0,0,z),0,-(34-z)/8.5,1) pilot(c,{still=true,ra=2.7+.3*sin(t*18),la=-2.7,rl=.8*sin(t*17),ll=-.8*sin(t*17)},"shock") bald(DR+V(0,0,-7.6),0,{ra=2.05,la=-2.2,lout=20,tilt=6},yap(t,true)) puffs(DR+V(0,0,z+7),t,4,3) end,D)
N(SFE+.04,function(t,k,u) SHK=.3 local z=lerp(12,-16,u) sh(DR+V(lerp(-13,-11,u),5,-27),DR+V(0,7,-4),lerp(58,54,u)) local c=btank(DR+V(0,0,z),0,-(34-z)/8.5,1) pilot(c,{still=true,ra=2.7,la=-2.7+.4*sin(t*19),rl=.8*sin(t*17),ll=-.8*sin(t*17)},"shock") local f=sm(.25,.4,u) bald(DR+V(0,.1,-7.6),-90,{still=true,ra=2.7,la=-2.7,lean=-86*f},"shock") puffs(DR+V(0,0,z+5),t,5,4) end,D)
N("it is not",function(t,k,u) sh(DR+V(lerp(.8,.2,u),9.6,lerp(-14,-12.6,u)),DR+V(0,.6,-6.6),lerp(44,36,u)) bald(DR+V(0,.3,-10),0,{still=true,ra=.25,la=-.25,rout=38,lout=38,lean=86},k>.9 and "sad" or yap(t)) puffs(DR+V(0,0,-5),t,5,2) sol(1,DR+V(4.6,0,-3),20,{look=10,nod=-24,ra=.4}) sol(2,DR+V(-4.6,0,-3),-20,{look=-10,nod=-24,ra=.4}) end,D)
N("and remember my",function(t,k,u) sh(NR+V(lerp(1.4,.3,u),6.3,-9.4),NR+V(0,6.1,3),lerp(41,35,u)) room() game.Lighting.ExposureCompensation=-.95+(sin(t*31)>.7 and -.5 or 0) F.note3:ScaleTo(.62) put("note3",CF(NR+V(-1.45,5.6,-.4))*A(-.1,.06*sin(t*3),.05*sin(t*4))) bald(NR+V(1.7,1.5,2.4),0,{ra=2.05,la=-1.6,lout=-8,nod=-8,look=8},yap(t)) end,"news")
N("i know who",function(t,k,u) sh(T0+V(lerp(1.6,.4,u),4.7,-15),T0+V(0,4.5,-5),lerp(43,36,u)) bald(T0+V(2.2,0,-7),24,{ra=2,la=-1.6,lean=6,look=12},yap(t,true)) mail(T0+V(-2.6,0,-5.6),-14,{ra=.3,la=-1.3,look=-14},"bored") amb(T0,t,5,6) end,D)
N("it was the",function(t,k,u) SHK=k<.3 and .12 or 0 sh(T0+V(lerp(-1.4,-2.2,u),4.8,lerp(-13,-10.6,u)),T0+V(-2.2,4.7,-5),lerp(38,30,u)) mail(T0+V(-2.4,0,-5.6),0,{ra=.3,la=-1.3},"shock") bald(T0+V(1.4,0,-4.6),60,{ra=1.9,la=-1.62,look=20},"happy") amb(T0,t,5,6) end,D)
N("bob i just",function(t,k,u) sh(T0+V(lerp(-1.6,-2.4,u),4.7,lerp(-12,-10.4,u)),T0+V(-2.4,4.5,-5),lerp(37,31,u)) mail(T0+V(-2.4,0,-5.6),-4,{ra=1.5,la=-1.5,rout=24,lout=24,tilt=5},yap(t)) amb(T0,t,5,6) end,D)
N("that's what a",function(t,k,u) sh(T0+V(lerp(1.4,.4,u),4.8,lerp(-13.4,-11,u)),T0+V(.4,4.7,-6),lerp(38,31,u)) bald(T0+V(.6,0,-6.6),0,{ra=2.05,la=-2.5,lean=10,tilt=6*sin(t*3)},yap(t,true)) mail(T0+V(-3.6,0,-3),-20,{ra=2.4,re=1.3,rout=-12,la=-.3,nod=-10},"bored") amb(T0,t,5,6) end,D)
N("but look at",function(t,k,u) sh(RM+V(lerp(2,.6,u),5.2,-11.2),RM+V(0,4,0),lerp(54,48,u)) bald(RM+V(-2.7,0,5),-14,{ra=2.05,la=-1.4,look=-10,lean=8,nod=-10},yap(t)) rmo(CF(RM+V(2.9,.05,4.8))*A(0,rad(16),0),1.2) put("sbed",CF(RM+V(0,0,9.2))*A(0,1.57,0)) end,"bunk")
N("somebody dug a",function(t,k,u) sh(RM+V(0,lerp(4,-20,sm(.1,1,u)),lerp(-1.2,-.4,u)),RM+V(0,-74,1),lerp(66,58,u)) end,"bunk")
N("right under optic's",function(t,k,u) sh(RM+V(lerp(.5,0,u),-9,.2),RM+V(0,4,-.2),lerp(70,62,u)) bald(RM+V(-3.7,0,-.6),-90,{ra=2,la=-1.6,lean=30,nod=-24},"worry") rmo(CF(RM+V(3.8,.05,-.4))*A(0,rad(90),0),1.1) end,"bunk")
N("so who should",function(t,k,u) sh(RM+V(lerp(-1,0,u),5,-11.4),RM+V(0,4,0),lerp(54,49,u)) bald(RM+V(-2.7,0,5),-4,{ra=2.05,la=-2.3,lout=16},yap(t,true)) rmo(CF(RM+V(2.9,.05,4.8))*A(0,rad(8),0),1.3) lab("q4","WHO GOES IN?",RM+V(0,8.9,5),1.15*pop(k,.1,.35),GLD) put("sbed",CF(RM+V(0,0,9.2))*A(0,1.57,0)) end,"bunk")
N("comment bob or",function(t,k,u) local s=k<.95 and -1 or 1 sh(RM+V(s*3.6,s<0 and 5 or 3.4,lerp(-10.6,-9,u)),RM+V(s*4.6,s<0 and 4.7 or 3,-2),lerp(37,30,u)) bald(RM+V(-4.6,0,-2.6),0,{ra=2.05,la=-2.3},yap(t)) rmo(CF(RM+V(4.6,.05,-2.6))*A(0,rad(10*sin(t*6)),0),1.3,false) lab("q5",s<0 and "BOB" or "RACCOON",RM+V(s*4.6,s<0 and 7.2 or 5.7,-2.6),.95,s<0 and GRN or GLD) end,"bunk")
N("and subscribe to",function(t,k,u) sh(NR+V(0,6.4,lerp(-8.6,-6.8,u)),NR+V(0,7,3),lerp(42,38,u)) room({nosign=true}) sc4(NR+V(0,10.6,6),.5) bald(NR+V(0,1.5,2.4),0,{ra=2.05,la=-1-.25*sin(t*10),le=.3,lean=6},yap(t,true)) lab("s1","SUBSCRIBE",NR+V(0,5.1+.05*sin(t*6),.2),.85*pop(k,.05,.35),RED2) end,"news")
N(NM-.1,function(t,k,u) SHK=.05 local x=lerp(-7,-3.9,sm(0,.8,u)) sh(RM+V(lerp(-1,-1.8,u),5.2,-11.4),RM+V(lerp(-5,-4.2,u),3.8,0),lerp(56,52,u)) bald(RM+V(x,0,-.4),-90,{ra=2.7+.4*sin(t*20),la=-2.7+.4*sin(t*19),lean=-16+4*sin(t*14)},yap(t)) rmo(CF(RM+V(x-2.3,.05+.1*math.abs(sin(t*14)),-.4))*A(0,rad(-90),0),1.2) put("sbed",CF(RM+V(0,0,9.2))*A(0,1.57,0)) end,"bunk")
