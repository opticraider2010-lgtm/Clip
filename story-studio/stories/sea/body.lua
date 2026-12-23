local BO,DP,TH,SH,CO2=V(4900,300,0),V(5100,300,0),V(5300,300,0),V(5500,300,0),V(5700,300,0) SC.SeaKing=11 SC.Boy=.74 SC.Fisher=.95
FS.SeaKing={w=.18,h=.86,r=.5,sp=.17,slant=6,iris=.55,brow=RGB(50,120,96),bw=.24,bh=.07,bushy=true,bags=true,nose=.1,mw=1} IRIS.SeaKing=RGB(240,190,70) FS.Boy={w=.21,h=1.12,r=.5,sp=.17,slant=0,iris=.7,brow=RGB(96,62,40),bw=.16,bh=.04,mw=.8} IRIS.Boy=RGB(230,170,60)
FS.Fisher={w=.17,h=.76,r=.5,sp=.17,slant=5,iris=.6,droop=.2,brow=RGB(222,224,230),bw=.2,bh=.06,bushy=true,lines=true,nose=.1,tache=RGB(222,224,230),my=.77,mw=.8} IRIS.Fisher=RGB(80,120,150)
ENV.nsea={0.4,-12,1.6,C3(96,112,160),C3(90,106,156),.34,C3(70,90,140),1.6,C3(214,226,255),.05,.4} ENV.under={0.4,-12,1.6,C3(90,150,180),C3(80,140,176),.52,C3(30,110,150),2.2,C3(200,240,255),.15,.4} ENV.hallw={0.4,-12,2.6,C3(158,190,204),C3(140,178,200),.3,C3(30,96,140),1.7,C3(226,244,255),.16,.45} ENV.rise={6.8,-12,2.6,C3(150,130,120),C3(170,146,130),.28,C3(255,214,170),1.4,C3(255,240,222),.2,.35}
ENV.home={14,-12,1.6,C3(140,140,144),C3(150,150,154),.12,C3(230,240,255),.6,C3(255,250,240),.2,.3}
local wv={} for _,s in {"boats","shore"} do for _,x in workspace.Set[s]:GetChildren() do if x.Name=="wave" then wv[#wv+1]={x,x.CFrame} end end end local function waves(t,a) for i,q in wv do q[1].CFrame=q[2]+V(0,a*sin(t*1.6+q[2].X*.09+q[2].Z*.17),0) end end
local pn={} for _,x in workspace.Set.deep:GetChildren() do if x.Name=="doorL" or x.Name=="panel" then pn[#pn+1]={x,x.CFrame} end end local function door(g) for _,q in pn do q[1].CFrame=q[2]+V(0,g*66,0) end end
local st,ey={},{} for _,x in workspace.Set.kids:GetChildren() do if x.Name=="st" then st[#st+1]={x,x.Color,Color3.fromHSV((math.floor(x.Position.X*3+x.Position.Z)%12)/12,.5,.95)} else ey[#ey+1]=x end end local function kids(g,e) for i,q in st do q[1].Color=q[2]:Lerp(q[3],g) end for i,x in ey do x.Transparency=(e*#ey>=(i*7)%#ey) and 0 or 1 end end
local function bub(o,t) for i=1,60 do put("bub"..i,CF(o+V(sin(i*7.13)*10+.5*sin(t*2+i),((t*(1.4+i%4*.5)+i*.83)%16),-4+(i*3.7%22)))) end end
local function rain(o,t) for i=1,60 do put("rain"..i,CF(o+V(sin(i*7.13)*12,16-((t*26+i*1.7)%17),-5+(i*3.7%22)))*A(0,0,.12)) end end
local function fish(o,t) for i=1,14 do local a=t*.5+i*.45 local r=6+i%4*2.4 put("fish"..i,CF(o+V(cos(a)*r,(i%7)*1.6-4+sin(t+i)*.6,sin(a)*r))*A(0,-a+pi,0)) end end
local function coat(m) F.coat:ScaleTo(.8) put("coat",m.Torso.CFrame) end
local function milo(p,yaw,ph,am,o,f) local m=who("Milo",p,yaw,ph,am,o,f) coat(m) return m end
local function swim(p,yaw,t,o,f) o=o or {} o.lean=o.lean or -24 o.ra=o.ra or 2.2+.5*sin(t*3) o.la=o.la or -2.2-.5*sin(t*3+1) return milo(p+V(0,.2*sin(t*2),0),yaw,t*5,.6,o,f) end
local function king(p,yaw,o,f) local m=who("SeaKing",TH+p,yaw,0,0,o or {},f or "stern") F.seacrown:ScaleTo(11) put("seacrown",m.Head.CFrame*CF(0,9,0)) F.beard:ScaleTo(11) put("beard",m.Head.CFrame) return m end
local function boat(p,yaw,t) local b=CF(p+V(0,.4+.35*sin(t*1.6),0))*A(.05*sin(t*1.3),rad(yaw),.05*sin(t*1.6)) put("boat",b) put("blamp",b*CF(0,4.2,-4.6)) return b end
N("in this world",function(t,k,u) door(0) shoot(DP+V(lerp(-10,2,u),lerp(16,8,u),-24),DP+V(0,lerp(14,30,u),62),lerp(54,58,u)) fish(DP+V(4,14,16),t) bub(DP+V(0,0,-10),t) end,"under")
N("and last night i",function(t,k,u) door(0) SHK=.15*knock(k,.9) shoot(DP+V(lerp(-4,-2,u),4.8,49),DP+V(-.4,5.8,62),lerp(50,42,u)) swim(DP+V(-.6,1.4,59),180,t,{lean=0,ra=1.7+.5*knock(k,.9)},"worry") fish(DP+V(4,8,58),t) bub(DP+V(0,0,52),t) end,"under")
N("somebody has to",function(t,k,u) door(0) shoot(DP+V(lerp(5,2,u),6,34),DP+V(-1,9,62),lerp(50,46,u)) swim(DP+V(-1,3,56),180,t,{lean=0,ra=1.7+.4*knock(k,.4)},"worry") bub(DP+V(0,0,46),t) end,"under")
N("if we knock",function(t,k,u) waves(t,.3) shoot(BO+V(lerp(-6,-2,u),7,-18),BO+V(0,4,60),lerp(46,42,u)) boat(BO+V(3,0,8),20,t) end,"nsea")
N("if we don't",function(t,k,u) waves(t,3.4) SHK=.15 shoot(BO+V(0,7,-16),BO+V(0,10,60),lerp(48,54,u)) boat(BO+V(0,3*sin(t*2.6),14),14,t*2.4) rain(BO+V(0,2,-6),t) end,"nsea")
N("this year they",function(t,k,u) shoot(CO2+V(lerp(-1.4,0,u),4.2,-7),CO2+V(0,3.4,4),lerp(41,34,u)) who("Ava",CO2+V(0,0,3.6),0,0,0,{ra=.4,la=-.4,s=.9},"sad") end,"home")
N("she's six",function(t,k,u) shoot(CO2+V(.2,3.2,-3.2),CO2+V(0,2.8,3),lerp(35,29,u)) who("Ava",CO2+V(0,0,2.6),0,0,0,{ra=1.4,la=-1.4,s=.9,tilt=5},"worry") end,"home")
N("so that night",function(t,k,u) shoot(CO2+V(lerp(2,.4,u),4.4,-6),CO2+V(0,3.7,3),lerp(40,34,u)) milo(CO2+V(0,0,2.6),0,0,0,{ra=1.4*(1-u),la=-1.4*(1-u)},"stern") end,"nsea")
N("and i got in",function(t,k,u) waves(t,.5) shoot(BO+V(lerp(-7,-5,u),5,-8),BO+V(0,3.4,6),lerp(47,42,u)) boat(BO+V(0,0,7),20,t) milo(BO+V(0,.8+.3*sin(t*1.6),5.6),14,0,0,{ra=.8,la=-.8},"worry") end,"nsea")
N("the old fisherman",function(t,k,u) waves(t,.6) shoot(BO+V(lerp(9,6,u),5,-7),BO+V(0,4,7),lerp(48,44,u)) local b=boat(BO+V(lerp(-2,1,u),0,8),60,t) who("Fisher",(b*CF(0,.5,2.6)).Position,60,0,0,{ra=1.4+.4*sin(t*3),la=-1.4-.4*sin(t*3)},"stern") milo((b*CF(0,.5,-1.8)).Position,20,0,0,{ra=.6,la=-.6},"worry") put("oar",b*CF(2.8,1.6,1)*A(.4+.3*sin(t*3),1.57,0)) end,"nsea")
N("he said knock",function(t,k,u) waves(t,.5) shoot(BO+V(.4,5.6,-3),BO+V(0,5.2,5),lerp(38,30,u)) who("Fisher",BO+V(0,.6,4.6),0,0,0,{ra=2.6*pop(k,.2,.5),la=-.4},yap(t)) put("blamp",CF(BO+V(1.9,4.2,4))) end,"nsea")
N("i said what",function(t,k,u) waves(t,.5) shoot(BO+V(-.4,5,-2),BO+V(0,4.3,4),lerp(39,33,u)) milo(BO+V(0,.6,3.4),0,0,0,{ra=1.2,la=-1.2,rout=20,lout=-20},yap(t)) end,"nsea")
N("but he had",function(t,k,u) waves(t,.5) local g=sm(.2,1,k) shoot(BO+V(lerp(-3,-5,u),4.6,-8),BO+V(lerp(0,-1,u),lerp(4.4,2,g),5),lerp(44,40,u)) boat(BO+V(3,0,8),0,t) who("Fisher",BO+V(2,.8,5),50,0,0,{ra=1.6,la=-1.6,lean=-12},"grit") milo(BO+V(lerp(0,-3,g),lerp(1.2,-4,g*g)+2*sin(g*2.4),4.4),0,0,0,{ra=2.8,la=-2.8,tilt=20*g,lean=20*g},"shock") end,"nsea")
N("i went down past the fish",function(t,k,u) door(0) shoot(DP+V(0,44,-14),DP+V(0,lerp(46,40,u),6),lerp(48,42,u)) swim(DP+V(0,lerp(44,38,u),6),14,t,{lean=10},"shut") fish(DP+V(0,43,9),t*1.5) bub(DP+V(0,34,0),t) end,"under")
N("i went down past the whales",function(t,k,u) door(0) shoot(DP+V(lerp(6,0,u),24,-22),DP+V(0,26,20),lerp(54,50,u)) for i=1,3 do F["whale"..i]:ScaleTo(1.2) put("whale"..i,CF(DP+V(-24+i*12+t%6*2,20+i*7+sin(t+i),16+i*9))*A(0,-1.4,.05*sin(t))) end swim(DP+V(-2,24,2),160,t,{},"shock") bub(DP+V(0,18,-6),t) end,"under")
N("and then i saw",function(t,k,u) door(0) shoot(DP+V(0,5,-13),DP+V(0,lerp(10,28,u),62),lerp(48,62,u)) swim(DP+V(0,1.4,-4),180,t,{lean=0},"shock") bub(DP+V(0,0,-6),t) end,"under")
N("i knocked one",function(t,k,u) door(0) SHK=.2*knock(k,.7) shoot(DP+V(lerp(4,2,u),5.6,50),DP+V(-.4,5.6,62),lerp(46,40,u)) swim(DP+V(-.6,1.4,59),180,t,{lean=0,ra=1.7+.6*((k>.6 and math.abs(sin((k-.6)*3.6))) or 0)},"stern") bub(DP+V(0,0,52),t) end,"under")
N("and it opened",function(t,k,u) door(sm(.1,1.4,k)) SHK=.2 shoot(DP+V(0,5,22),DP+V(0,lerp(12,24,u),64),lerp(54,60,u)) swim(DP+V(0,1.4,34),180,t,{lean=0},"shock") bub(DP+V(0,0,30),t) end,"under")
N("behind it was",function(t,k,u) kids(0,0) shoot(TH+V(lerp(-6,0,u),4,-6),TH+V(0,lerp(26,38,u),80),lerp(58,62,u)) king(V(0,0,86),0,{ra=.4,la=-.4}) bub(TH+V(0,0,2),t) end,"hallw")
N("he was the king",function(t,k,u) shoot(TH+V(0,44,34),TH+V(0,50,86),lerp(46,38,u)) king(V(0,0,86),0,{ra=.6,la=-.6,look=8*sin(t)}) end,"hallw")
N("he said what",function(t,k,u) SHK=.06 shoot(TH+V(2,46,46),TH+V(0,48,86),lerp(42,35,u)) king(V(0,0,86),0,{nod=-8,ra=.6,la=-.6},yap(t)) end,"hallw")
N("that was the",function(t,k,u) shoot(TH+V(0,3.9,-4),TH+V(0,3.7,3),lerp(36,28,u)) milo(TH+V(0,0,2.4),0,0,0,{ra=.4,la=-.4},"shock") bub(TH+V(0,0,3),t) end,"hallw")
N("and behind him",function(t,k,u) kids(0,0) shoot(TH+V(lerp(-10,4,u),7,4),TH+V(lerp(-4,2,u),3.6,34),lerp(48,44,u)) bub(TH+V(0,0,16),t) end,"hallw")
N("a hundred stone",function(t,k,u) kids(0,0) shoot(TH+V(lerp(8,9.4,u),4.4,9),TH+V(8,3.2,24),lerp(42,34,u)) bub(TH+V(8,0,14),t) end,"hallw")
N("he leaned closer",function(t,k,u) SHK=.05 shoot(TH+V(0,44,lerp(30,38,u)),TH+V(0,46,78),lerp(46,40,u)) king(V(0,0,84),0,{lean=lerp(0,-16,u),nod=-10,ra=1,la=-1}) end,"hallw")
N("he said you are",function(t,k,u) shoot(TH+V(-2,40,44),TH+V(0,44,80),lerp(42,34,u)) king(V(0,0,84),0,{lean=-14,nod=-12,ra=1.2,la=-.6},yap(t)) end,"hallw")
N("and up above",function(t,k,u) waves(t,5) SHK=.2 shoot(BO+V(0,9,60),BO+V(0,12,140),lerp(50,46,u)) rain(BO+V(0,6,70),t) end,"nsea")
N("i could have",function(t,k,u) shoot(TH+V(lerp(1.4,.4,u),3.9,-5),TH+V(0,3.6,3),lerp(37,31,u)) milo(TH+V(0,0,2.4),0,0,0,{ra=.2,la=-.2,nod=-12},"worry") bub(TH+V(0,0,3),t) end,"hallw")
N("but i thought",function(t,k,u) shoot(CO2+V(lerp(1,-.6,u),4,-7),CO2+V(0,3,4),lerp(40,34,u)) who("Ava",CO2+V(0,0,3.6),0,t*7,.3,{ra=2.6+.4*sin(t*9),la=-.5,s=.9,up=.3*math.abs(sin(t*7))},"happy") end,"home")
N("i said my name",function(t,k,u) shoot(TH+V(0,3.6,-3.4),TH+V(0,3.6,3),lerp(35,27,u)) milo(TH+V(0,0,2.4),0,0,0,{ra=.7,la=-.7,nod=8},k<1 and yap(t) or "stern") end,"hallw")
N("and you can't",function(t,k,u) shoot(TH+V(4,3,-9),TH+V(0,18,60),lerp(56,60,u)) milo(TH+V(1.4,0,0),180,0,0,{ra=.6,la=-.6,nod=20},"grit") king(V(0,0,84),0,{ra=.6,la=-.6},"shock") end,"hallw")
N("everything stopped",function(t,k,u) shoot(TH+V(0,46,42),TH+V(0,49,86),lerp(42,38,u)) king(V(0,0,86),0,{still=true,ra=.3,la=-.3},"shock") end,"hallw")
N("the king sat",function(t,k,u) shoot(TH+V(lerp(-8,-2,u),6,-4),TH+V(0,28,90),lerp(58,52,u)) local g=sm(0,1.4,k) king(V(0,lerp(0,-2.4,g),lerp(88,94,g)),0,{rl=1.5*g,ll=-1.5*g,ra=.5,la=-.5,nod=-14*g},"sad") end,"hallw")
local function sit(t,k,u,x,f,o) o=o or {} o.rl=1.5 o.ll=-1.5 shoot(TH+V(x,41,lerp(40,46,u)),TH+V(0,44,94),lerp(44,37,u)) king(V(0,-2.4,94),0,o,f) end
N("he said a thousand",function(t,k,u) sit(t,k,u,3,math.floor(t/.12)%2==0 and "sadtalk" or "sad",{nod=-8}) end,"hallw")
N("i had a son",function(t,k,u) waves(t,3.4) shoot(BO+V(lerp(4,1,u),8,-14),BO+V(0,4,12),lerp(48,42,u)) local b=boat(BO+V(0,1.4*sin(t*2.6),12),-16,t*2.2) who("Boy",(b*CF(0,.6,0)).Position,-10,0,0,{ra=2.6,la=-2.6},"shock") rain(BO+V(0,2,-2),t) end,"nsea")
N("i only wanted",function(t,k,u) sit(t,k,u,-2,math.floor(t/.12)%2==0 and "sadtalk" or "cry",{nod=-12,ra=.9,la=-.9}) end,"hallw")
N("he was never",function(t,k,u) shoot(TH+V(0,4,-3.6),TH+V(0,3.7,3),lerp(35,29,u)) milo(TH+V(0,0,2.4),0,0,0,{ra=.5,la=-.5,nod=10},"sad") bub(TH+V(0,0,3),t) end,"hallw")
N("so i took",function(t,k,u) shoot(TH+V(lerp(-9,-6,u),6,-8),TH+V(2,5,14),lerp(52,46,u)) F.hand:ScaleTo(.8) put("hand",CF(TH+V(4,2.4,15))*A(0,.3,0)) milo(TH+V(-.6,0,6.6),215,0,0,{ra=1.5,la=-1.5},"smile") bub(TH+V(0,0,2),t) end,"hallw")
N("i said then",function(t,k,u) shoot(TH+V(.4,4,-3.4),TH+V(0,3.7,3),lerp(36,30,u)) milo(TH+V(0,0,2.4),0,0,0,{ra=1.4,la=-.4},yap(t)) end,"hallw")
N("and one by one",function(t,k,u) kids(.5*u,u) shoot(TH+V(lerp(-9,6,u),6,5),TH+V(lerp(-5,4,u),3.6,34),lerp(48,44,u)) bub(TH+V(0,0,16),t) end,"hallw")
N("the last one",function(t,k,u) kids(.6,1) shoot(TH+V(lerp(1,.2,u),3.6,lerp(24,38,u)),TH+V(0,3.3,60),lerp(44,34,u)) who("Boy",TH+V(0,0,52),0,0,0,{ra=.4,la=-.4,nod=16},"worry") end,"hallw")
N("dad",function(t,k,u) shoot(TH+V(0,3.5,47),TH+V(0,3.2,52),lerp(34,30,u)) who("Boy",TH+V(0,0,52),0,0,0,{ra=1.4,la=-.4,nod=18},"talk") end,"hallw")
N("that morning",function(t,k,u) waves(t,.3) shoot(SH+V(lerp(-6,0,u),5,-17),SH+V(0,5,20),lerp(50,46,u)) for i,q in {{"Boy",0,8},{"Milo",-2.4,6},{"Dex",3,7},{"Kai",-5.4,9},{"Zom9",0,0}} do if F:FindFirstChild(q[1]) then who(q[1],SH+V(q[2],0,q[3]-u*3),0,t*7+i,.8,{ra=i%2==0 and 2.6 or nil},"happy") end end who("Ava",SH+V(4.6,0,lerp(-6,0,u)),130,t*10,1,{ra=2.6,la=-2.6},"happy") end,"rise")
N("and once a year",function(t,k,u) SHK=.1*knock(k,1.2) shoot(CO2+V(lerp(3,0,u),5,-9),CO2+V(0,4.6,12),lerp(44,38,u)) put("dleaf",CF(CO2+V(0,4.6,13))) who("Ava",CO2+V(-2.6,0,6),165,0,0,{look=10},"smile") end,"home")
N("but now it",function(t,k,u) SHK=.1*knock(k,.3) shoot(CO2+V(0,4.6,lerp(-2,3,u)),CO2+V(0,4.6,13),lerp(42,36,u)) put("dleaf",CF(CO2+V(0,4.6,13))) end,"home")
N("and we always",function(t,k,u) local g=pop(k,.1,.7) shoot(CO2+V(lerp(-1,0,u),4.6,-7),CO2+V(0,4.6,14),lerp(44,40,u)) put("dleaf",CF(CO2+V(3,4.6,13))*A(0,-1.9*g,0)*CF(-3,0,0)) if g>.3 then who("Boy",CO2+V(0,0,14.6),0,0,0,{ra=2.6+.4*sin(t*10),la=-.4},"happy") end who("Milo",CO2+V(-2.8,0,6),150,0,0,{ra=2.2},"happy") who("Ava",CO2+V(2.8,0,5),200,0,0,{la=-2.6},"happy") end,"home")
