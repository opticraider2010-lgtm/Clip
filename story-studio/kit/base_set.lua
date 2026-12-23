local P=game:GetService("Players") local V,CF,A,C=Vector3.new,CFrame.new,CFrame.Angles,Color3.fromRGB
workspace.StreamingEnabled=false P.CharacterAutoLoads=false
for _,n in {"Vid","Set"} do local o=workspace:FindFirstChild(n) if o then o:Destroy() end end
local F=Instance.new("Folder") F.Name="Vid" F.Parent=workspace local S=Instance.new("Folder") S.Name="Set" S.Parent=workspace
local SM=Enum.Material.SmoothPlastic
local function part(p,size,cf,col,mat,shape) local x=Instance.new("Part") x.Anchored=true x.CanCollide=false x.CanQuery=false x.Size=size x.CFrame=cf x.Color=col x.Material=mat or SM if shape then x.Shape=shape end x.TopSurface=0 x.BottomSurface=0 x.Parent=p return x end
local function model(n,p) local m=Instance.new("Model") m.Name=n m.Parent=p or F return m end
-- people
local function dye(m,col) for _,x in m:GetDescendants() do if x.Name=="Handle" then x.Color=col for _,k in x:GetChildren() do if k:IsA("SpecialMesh") then k.TextureId="" k.VertexColor=V(1,1,1) end end if x:IsA("MeshPart") then x.TextureID="" end end end end
local miloHair,avaHair,dexHair="62234425,63690008","376526888","295456068"
local cast={Milo={miloHair,398635081,129458426,C(255,214,170)},MiloG={miloHair,398635081,129458426,C(255,214,170)},
 Ava={avaHair,382537702,382537569,C(234,184,146)},AvaG={avaHair,382537702,382537569,C(234,184,146),C(225,228,235)},
 Dex={dexHair,398633584,398633812,C(160,95,53)},DexG={dexHair,398633584,398633812,C(160,95,53),C(225,228,235)},
 Shade={"",0,0,C(6,6,10)},
 Dad={"295456068",0,0,C(255,214,170),C(58,40,30)},
 Kai={"376524487",607785314,129458426,C(255,204,153),C(120,46,30)},Grandpa={miloHair,0,0,C(255,214,170),C(206,208,214)}}
local rep={}
for n,c in cast do local d=Instance.new("HumanoidDescription") d.HairAccessory=c[1] d.Shirt=c[2] d.Pants=c[3]
 for _,p in {"HeadColor","TorsoColor","LeftArmColor","RightArmColor","LeftLegColor","RightLegColor"} do d[p]=c[4] end
 if n=="Grandpa" then d.TorsoColor=C(122,78,48) d.LeftArmColor=C(122,78,48) d.RightArmColor=C(122,78,48) d.LeftLegColor=C(92,92,104) d.RightLegColor=C(92,92,104) end
 if n=="Dad" then d.TorsoColor=C(62,104,150) d.LeftArmColor=C(62,104,150) d.RightArmColor=C(62,104,150) d.LeftLegColor=C(60,54,60) d.RightLegColor=C(60,54,60) end
 local m=P:CreateHumanoidModelFromDescription(d,Enum.HumanoidRigType.R6) m.Name=n if m:FindFirstChild("Animate") then m.Animate:Destroy() end
 m.Humanoid.DisplayDistanceType=Enum.HumanoidDisplayDistanceType.None m.Humanoid.BreakJointsOnDeath=false m.HumanoidRootPart.Anchored=true m.Parent=F m:PivotTo(CF(40,6.2,77))
 if c[5] then dye(m,c[5]) end
 if n:sub(-1)=="G" then local h=Instance.new("Highlight") h.FillColor=C(150,235,255) h.FillTransparency=.55 h.OutlineColor=C(190,250,255) h.OutlineTransparency=.05 h.DepthMode=Enum.HighlightDepthMode.Occluded h.Parent=m local l=Instance.new("PointLight") l.Color=C(130,225,255) l.Range=9 l.Brightness=.5 l.Parent=m.Torso end
 local k=0 for _,x in m:GetChildren() do if x:IsA("Accessory") then k+=1 end end rep[#rep+1]=n..k end
-- shoes
local RED,WH=C(225,40,45),C(250,250,250)
for _,n in {"MiloL","MiloR","MiloGL"} do local m=model("shoe_"..n) local b=part(m,V(1.14,.5,1.34),CF(),RED) part(m,V(1.18,.18,1.44),CF(0,-.3,-.02),C(74,76,88)) part(m,V(.6,.1,.5),CF(0,.27,-.3),WH) m.PrimaryPart=b if n=="MiloGL" then local h=Instance.new("Highlight") h.FillColor=C(150,235,255) h.FillTransparency=.6 h.OutlineTransparency=1 h.Parent=m end end
for _,n in {"MiloR","MiloGR"} do local m=model("sock_"..n) m.PrimaryPart=part(m,V(1.08,.62,1.08),CF(),WH) part(m,V(1.1,.1,1.1),CF(0,.12,0),RED) end
local kn=model("knots") kn.PrimaryPart=part(kn,V(.05,.05,.05),CF(),WH) for i=0,8 do part(kn,V(.24,.24,.24),CF((i%3-1)*.3,(i//3)*.2+.3,-.45+(i//3)*.16),i%2==0 and WH or C(255,235,150),SM,Enum.PartType.Ball) end
-- props
local st=model("stick") st.PrimaryPart=part(st,V(3.3,.2,.2),CF()*A(0,0,math.pi/2),C(120,70,35),Enum.Material.Wood,Enum.PartType.Cylinder) part(st,V(.75,.24,.24),CF(0,1.65,-.25)*A(0,math.pi/2,0),C(120,70,35),Enum.Material.Wood,Enum.PartType.Cylinder)
local function sandwich(n) local m=model(n) m.PrimaryPart=part(m,V(1.5,.28,1.5),CF(),C(235,185,110)) part(m,V(1.65,.12,1.65),CF(0,.2,0),C(90,190,60)) part(m,V(1.5,.14,1.5),CF(0,.32,0),C(220,60,45)) part(m,V(1.6,.1,1.6),CF(0,.43,0),C(255,205,60)) part(m,V(1.5,.3,1.5),CF(0,.62,0),C(235,185,110)) end sandwich("sandA") sandwich("sandB")
local he=model("helmet") he.PrimaryPart=part(he,V(1.85,1.85,1.85),CF(),C(255,180,20),SM,Enum.PartType.Ball) part(he,V(.16,2.05,2.05),CF(0,-.4,-.05)*A(0,0,math.pi/2),C(255,180,20),SM,Enum.PartType.Cylinder) part(he,V(.3,.3,1.5),CF(0,.86,0),C(235,150,10))
for i=1,2 do local p=model("pillow"..i) p.PrimaryPart=part(p,V(2.4,1.8,.75),CF(),C(222,222,235),Enum.Material.Fabric) part(p,V(2.45,.18,.8),CF(0,.45,0),C(255,140,40)) part(p,V(2.45,.18,.8),CF(0,-.45,0),C(255,140,40)) end
local ck=model("cake") ck.PrimaryPart=part(ck,V(.9,3.2,3.2),CF()*A(0,0,math.pi/2),C(255,150,190),SM,Enum.PartType.Cylinder) part(ck,V(.3,3.3,3.3),CF(0,.5,0)*A(0,0,math.pi/2),WH,SM,Enum.PartType.Cylinder) part(ck,V(.8,2.1,2.1),CF(0,1,0)*A(0,0,math.pi/2),C(255,235,190),SM,Enum.PartType.Cylinder) part(ck,V(.2,2.2,2.2),CF(0,1.45,0)*A(0,0,math.pi/2),C(255,90,140),SM,Enum.PartType.Cylinder)
part(ck,V(.25,4,4),CF(0,-.55,0)*A(0,0,math.pi/2),C(235,235,240),SM,Enum.PartType.Cylinder)
for i=0,11 do local a=i/12*math.pi*2 local r=.85 part(ck,V(.1,.6,.1),CF(math.cos(a)*r,1.8,math.sin(a)*r),i%2==0 and C(80,200,255) or C(255,230,90)) part(ck,V(.16,.26,.16),CF(math.cos(a)*r,2.2,math.sin(a)*r),C(255,190,70),Enum.Material.Neon,Enum.PartType.Ball) end
for i=0,9 do local a=i/10*math.pi*2 part(ck,V(.36,.36,.36),CF(math.cos(a)*1.5,.68,math.sin(a)*1.5),C(220,30,50),SM,Enum.PartType.Ball) end
-- truck, front looks to -X
local tr=model("truck") local PK=C(255,120,170) tr.PrimaryPart=part(tr,V(1,1,1),CF(0,1,0),PK) tr.PrimaryPart.Transparency=1
part(tr,V(17,11,9),CF(9.5,8,0),WH) part(tr,V(17.1,1.4,9.1),CF(9.5,4,0),PK) part(tr,V(17.4,.8,9.4),CF(9.5,13.6,0),PK) part(tr,V(6.5,6,8.6),CF(-2.6,5.2,0),PK) part(tr,V(5,3.6,8.2),CF(-1.6,9.6,0),PK)
part(tr,V(.2,2.9,7.4),CF(-4.15,9.7,0),C(70,110,140),Enum.Material.Glass) part(tr,V(3.6,2.4,.2),CF(-1.6,9.8,-4.15),C(70,110,140),Enum.Material.Glass)
part(tr,V(.4,1.9,4.6),CF(-5.9,4.6,0),C(50,50,60)) for i=-2,2 do part(tr,V(.5,1.7,.25),CF(-6,4.6,i*.9),C(210,210,220)) end part(tr,V(.8,.9,9),CF(-6,2.8,0),C(225,225,235),Enum.Material.Metal)
for _,z in {-3.2,3.2} do part(tr,V(.5,1.5,1.5),CF(-5.95,5,z),C(255,245,200),Enum.Material.Neon,Enum.PartType.Cylinder) end
for _,x in {-2.8,5,14.5} do for _,z in {-4,4} do part(tr,V(1.3,3.6,3.6),CF(x,1.8,z)*A(0,math.pi/2,0),C(35,35,40),Enum.Material.Rubber,Enum.PartType.Cylinder) part(tr,V(1.4,1.7,1.7),CF(x,1.8,z)*A(0,math.pi/2,0),C(220,220,228),SM,Enum.PartType.Cylinder) end end
local sg=part(tr,V(15,7,.1),CF(9.5,8.6,-4.56),WH) local g=Instance.new("SurfaceGui") g.Face=Enum.NormalId.Front g.CanvasSize=Vector2.new(900,420) g.SizingMode=Enum.SurfaceGuiSizingMode.FixedSize g.Parent=sg local l=Instance.new("TextLabel") l.Size=UDim2.fromScale(1,1) l.BackgroundTransparency=1 l.Text="CAKE\nEXPRESS" l.FontFace=Font.new("rbxasset://fonts/families/FredokaOne.json") l.TextScaled=true l.TextColor3=PK l.Parent=g
-- rocking chair
local rc=model("chair") local WD=C(140,86,48) local WM=Enum.Material.Wood rc.PrimaryPart=part(rc,V(2.8,.3,2.6),CF(0,1.5,0),WD,WM) for i=-2,2 do part(rc,V(.3,3.4,.2),CF(i*.58,3.3,1.25),WD,WM) end part(rc,V(3,.4,.3),CF(0,5,1.25),WD,WM)
for _,x in {-1.4,1.4} do part(rc,V(.25,.25,2.6),CF(x,2.9,0),WD,WM) part(rc,V(.2,1.4,.2),CF(x,2.2,-1.1),WD,WM) part(rc,V(.25,1.3,.25),CF(x,.8,-1),WD,WM) part(rc,V(.25,1.3,.25),CF(x,.8,1),WD,WM) part(rc,V(.25,.25,3.8),CF(x,.15,0),WD,WM) end
-- phone for mom's order
-- street dressing
local d=model("dress",S) for x=8,98,1.5 do part(d,V(.75,2.1,.16),CF(x,4.1,84),C(214,210,204)) end part(d,V(91,.22,.12),CF(53,4.5,84.1),C(205,200,195)) part(d,V(91,.22,.12),CF(53,3.6,84.1),C(205,200,195))
local rng=Random.new(4) local fc={C(255,90,120),C(255,200,60),C(190,110,255),C(255,255,255),C(255,130,50)}
for i=1,110 do local x,z=rng:NextNumber(9,97),rng:NextNumber(85,87) part(d,V(.1,.8,.1),CF(x,2.7,z),C(60,140,50)) part(d,V(.5,.5,.5),CF(x,3.2+rng:NextNumber(0,.4),z),fc[rng:NextInteger(1,5)],SM,Enum.PartType.Ball) end
for x=-46,140,46 do part(d,V(.4,15,.4),CF(x,10.5,81.6),C(50,55,65),Enum.Material.Metal) part(d,V(.35,.35,3.4),CF(x,18,80),C(50,55,65),Enum.Material.Metal) part(d,V(1,.4,1.6),CF(x,17.8,78.4),C(255,235,180),Enum.Material.Neon) end
for i=0,40 do local x=8+i*2.2 local y=15.6-1.2*math.sin((i%16)/16*math.pi) part(d,V(.8,.8,.08),CF(x,y,82)*A(0,0,math.pi/4),fc[i%5+1]) end
local cl=workspace.Terrain:FindFirstChildOfClass("Clouds") or Instance.new("Clouds",workspace.Terrain) cl.Cover=.56 cl.Density=.75 cl.Color=C(255,250,240)
-- bedroom at (400,300,0): looks to +Z, open front
local b=model("room",S) local O=CF(400,300,0) local function rp(s,p,c,m,sh) return part(b,s,O*(typeof(p)=="Vector3" and CF(p) or p),c,m,sh) end
rp(V(30,1,26),V(0,-.5,2),C(170,115,70),Enum.Material.WoodPlanks) rp(V(30,16,1),V(0,8,13),C(120,170,215)) rp(V(1,16,26),V(-15,8,2),C(110,160,205)) rp(V(1,16,26),V(15,8,2),C(110,160,205)) rp(V(30,1,26),V(0,16.5,2),C(235,235,240)) rp(V(29,.7,.3),V(0,.4,12.4),WH)
rp(V(.3,9,9),CF(0,.05,1)*A(0,0,math.pi/2),C(240,120,90),Enum.Material.Fabric,Enum.PartType.Cylinder) rp(V(.32,6,6),CF(0,.06,1)*A(0,0,math.pi/2),C(255,225,150),Enum.Material.Fabric,Enum.PartType.Cylinder)
rp(V(7,1.4,11),V(-8,1.2,6.5),C(130,80,45),Enum.Material.Wood) rp(V(6.6,1,10.6),V(-8,2.2,6.5),WH,Enum.Material.Fabric) rp(V(6.9,1.1,7),V(-8,2.4,4.7),C(60,90,200),Enum.Material.Fabric) rp(V(7,5,.6),V(-8,3,12.2),C(130,80,45),Enum.Material.Wood) rp(V(4,.9,2.2),V(-8,3,10.6),C(250,250,255),Enum.Material.Fabric)
rp(V(6.6,6.6,.3),V(2,9,12.4),WH) local win=rp(V(5.8,5.8,.2),V(2,9,12.25),C(20,28,70),Enum.Material.Neon) win.Name="win" rp(V(.25,5.8,.3),V(2,9,12.1),WH) rp(V(5.8,.25,.3),V(2,9,12.1),WH) local mo=rp(V(.1,1.6,1.6),CF(3.3,10.4,12.1)*A(0,math.pi/2,0),C(255,250,220),Enum.Material.Neon,Enum.PartType.Cylinder) mo.Name="moon"
rp(V(6,9,1.8),V(10.5,4.5,11.4),C(150,95,55),Enum.Material.Wood) for r=0,2 do rp(V(5.4,2.3,1.5),V(10.5,1.9+r*2.8,10.9),C(95,60,35),Enum.Material.Wood) for i=0,8 do rp(V(.45,rng:NextNumber(1.4,2.1),1.2),V(8.2+i*.56,1.8+r*2.8,10.4),fc[rng:NextInteger(1,5)]:Lerp(C(40,60,120),.35)) end end
rp(V(2.6,3,2.4),V(-2.8,1.5,10.6),C(150,95,55),Enum.Material.Wood) rp(V(.3,1.3,.3),V(-2.8,3.6,10.6),C(230,230,235)) local lamp=rp(V(1.5,1.3,1.5),V(-2.8,4.7,10.6),C(255,205,120),Enum.Material.Neon) lamp.Name="lamp" local pl=Instance.new("PointLight") pl.Color=C(255,190,110) pl.Range=30 pl.Brightness=2.2 pl.Shadows=false pl.Parent=lamp
for i=0,14 do local x=-13.5+i*1.95 rp(V(.35,.35,.35),V(x,14.6-1.1*math.sin((i%5)/5*math.pi),12.2),fc[i%5+1],Enum.Material.Neon,Enum.PartType.Ball) end
for i,c in {C(255,110,90),C(90,220,160)} do rp(V(3,4,.15),V(-11.5+(i-1)*4.4,10,12.4),c) rp(V(1.4,1.4,.2),CF(-11.5+(i-1)*4.4,10.3,12.3)*A(0,0,i*.6),WH) end
rp(V(1.6,1.6,1.6),V(6,.8,4),C(255,90,70),SM,Enum.PartType.Ball) rp(V(1.3,1.3,1.3),V(-3,.65,5),C(90,190,255)) rp(V(1.3,1.3,1.3),V(-1.6,.65,5.6),C(255,215,70)) rp(V(1.3,1.3,1.3),V(-2.3,1.95,5.3),C(110,220,110))
local cp=Instance.new("PointLight") cp.Name="fill" cp.Range=34 cp.Brightness=.9 cp.Color=C(255,240,220) cp.Parent=rp(V(.2,.2,.2),V(0,13,-3),WH)

local WP=Enum.Material.WoodPlanks local WD2=C(112,66,38)
local function txt(p,face,t,col,font,cs) local g=Instance.new("SurfaceGui") g.Face=face g.CanvasSize=cs or Vector2.new(400,500) g.SizingMode=Enum.SurfaceGuiSizingMode.FixedSize g.Parent=p local l=Instance.new("TextLabel") l.Size=UDim2.fromScale(.9,.9) l.Position=UDim2.fromScale(.05,.05) l.BackgroundTransparency=1 l.Text=t l.TextScaled=true l.TextColor3=col l.FontFace=Font.new(font or "rbxasset://fonts/families/PermanentMarker.json") l.Parent=g return l end
local function light(p,c,r,br) local l=Instance.new("PointLight") l.Color=c l.Range=r l.Brightness=br l.Shadows=true l.Parent=p return l end
local function door(m,O,z,out) local D=C(120,34,34) local function q(s,p,c,mt,sh) return part(m,s,O*CF(p.X,p.Y,z+out*p.Z),c,mt,sh) end
 q(V(5.6,9.6,.5),V(0,4.8,0),C(236,228,214),Enum.Material.Wood) local d=q(V(4.6,9,.5),V(0,4.5,.12),D,Enum.Material.Wood) d.Name="door"
 for _,x in {-1.05,1.05} do q(V(1.6,2.9,.12),V(x,2.1,.4),C(96,24,26),Enum.Material.Wood) q(V(1.6,2.6,.12),V(x,7,.4),C(40,52,92),Enum.Material.Glass) q(V(.12,2.6,.16),V(x,7,.44),D) q(V(1.6,.12,.16),V(x,7,.44),D) end
 q(V(.5,.5,.5),V(-1.9,4.3,.75),C(230,180,70),Enum.Material.Metal,Enum.PartType.Ball) q(V(.5,1.2,.14),V(-1.9,4.6,.42),C(200,150,60),Enum.Material.Metal) q(V(.5,.5,.2),V(-1.9,5.6,.45),C(230,180,70),Enum.Material.Metal) end
-- hallway (500,300,0), open front, door in the back wall
local h=model("hall",S) local H=CF(500,300,0) local function hp(s,p,c,m,sh) return part(h,s,H*(typeof(p)=="Vector3" and CF(p) or p),c,m,sh) end
hp(V(18,1,34),V(0,-.5,-6),C(120,74,46),WP) hp(V(18,14,1),V(0,7,10.6),C(88,104,96)) hp(V(1,14,34),V(-9.4,7,-6),C(80,96,90)) hp(V(1,14,34),V(9.4,7,-6),C(80,96,90)) hp(V(18,1,34),V(0,14.4,-6),C(150,146,136))
for i=-8,8 do hp(V(.12,10,.1),V(i*1.06,8.6,10.05),C(104,122,110)) end hp(V(18,3.4,.3),V(0,1.7,10),C(222,212,196),Enum.Material.Wood) hp(V(18,.3,.5),V(0,3.5,9.95),C(236,228,214),Enum.Material.Wood) for i=-8,8 do hp(V(.12,2.6,.1),V(i*1.06,1.7,9.8),C(190,178,160)) end
hp(V(18,.8,.5),V(0,13.6,9.9),C(236,228,214),Enum.Material.Wood)
door(h,H,9.7,-1)
local sign=hp(V(2.3,2.5,.05),CF(0,5,9.05)*A(0,0,.05),C(250,240,205)) txt(sign,Enum.NormalId.Front,"RULE 1\nNEVER\nOPEN THE\nDOOR",C(190,20,25)) hp(V(.7,.25,.07),CF(0,6.2,9.03)*A(0,0,-.1),C(210,200,140))
hp(V(6,.1,17),V(0,.03,-1),C(120,30,38),Enum.Material.Fabric) hp(V(5,.12,16),V(0,.04,-1),C(156,54,52),Enum.Material.Fabric) hp(V(4.4,.14,2.4),V(0,.08,7.4),C(110,92,60),Enum.Material.Fabric)
-- side table, plant, pictures, clock, coats, lamps
hp(V(2.8,.3,1.8),V(6.4,3.2,8.6),WD2,Enum.Material.Wood) for _,x in {5.2,7.6} do hp(V(.25,3.1,.25),V(x,1.6,8),WD2) hp(V(.25,3.1,.25),V(x,1.6,9.2),WD2) end hp(V(1,1,1),V(7,3.85,8.7),C(210,120,80)) for i=0,7 do local a=i/8*6.28 hp(V(.2,1.7,.5),CF(7,4.9,8.7)*A(0,a,0)*A(.55,0,0)*CF(0,.4,0),C(60,130,70)) end
hp(V(.4,1,.4),V(5.8,3.8,8.6),C(230,200,150)) local tl=hp(V(1.3,1.1,1.3),V(5.8,4.8,8.6),C(255,200,120),Enum.Material.Neon) tl.Name="lampA" light(tl,C(255,176,96),22,1)
for i,x in {-6.6,6.4} do hp(V(2,2.4,.2),V(x,8.4,9.9),C(70,42,26),Enum.Material.Wood) hp(V(1.6,2,.1),V(x,8.4,9.75),i==1 and C(190,160,120) or C(120,150,170)) hp(V(.6,.6,.08),V(x,8.8,9.68),C(236,200,160)) hp(V(1.1,.8,.08),V(x,7.95,9.68),i==1 and C(60,90,170) or C(60,190,170)) end
hp(V(.3,3,3),CF(4.4,10.6,9.9)*A(0,math.pi/2,0),C(60,36,24),Enum.Material.Wood,Enum.PartType.Cylinder) local ck2=hp(V(.32,2.6,2.6),CF(4.4,10.6,9.8)*A(0,math.pi/2,0),C(245,238,220),SM,Enum.PartType.Cylinder)
for i=0,11 do local a=i/12*6.283 hp(V(.12,i%3==0 and .4 or .22,.06),CF(4.4,10.6,9.6)*A(0,0,a)*CF(0,1.05,0),C(40,30,30)) end hp(V(.14,1,.06),CF(4.4,10.6,9.56)*CF(0,.45,0),C(30,20,20)) hp(V(.18,.7,.06),CF(4.4,10.6,9.55)*A(0,0,math.pi/2)*CF(0,.3,0),C(30,20,20)) hp(V(.2,.2,.1),V(4.4,10.6,9.52),C(190,30,30),SM,Enum.PartType.Ball)
hp(V(3.4,.4,.3),V(-6.4,6.4,9.8),WD2,Enum.Material.Wood) for i,c in {C(190,60,50),C(230,190,70),C(50,80,150)} do hp(V(.9,2.7,.5),V(-7.6+i*.95,4.9,9.5),c,Enum.Material.Fabric) end hp(V(.9,.5,1.4),V(-7,.35,9),C(225,40,45)) hp(V(.9,.5,1.4),V(-5.8,.35,9),C(60,70,90))
local cl2=hp(V(1.8,.5,1.8),V(0,13.8,1),C(255,214,150),Enum.Material.Neon) cl2.Name="lampB" light(cl2,C(255,196,130),30,1)
-- porch (700,300,0): outside wall with the same door
local p=model("porch",S) local PO=CF(700,300,0) local function pp(s,q,c,m,sh) return part(p,s,PO*(typeof(q)=="Vector3" and CF(q) or q),c,m,sh) end
pp(V(260,1,260),V(0,-1.6,-40),C(48,74,44),Enum.Material.Grass) pp(V(22,1.2,9),V(0,-.6,5.6),C(120,104,88),WP) pp(V(8,.6,2),V(0,-.8,.2),C(120,104,88),WP) pp(V(6,.2,60),V(0,-1.05,-30),C(150,146,140),Enum.Material.Concrete)
pp(V(44,20,1),V(0,9,10.6),C(196,186,160)) for i=0,18 do pp(V(44,.08,.12),V(0,i*1.05,10.05),C(150,142,122)) end door(p,PO,9.7,-1)
pp(V(24,.6,11),V(0,12.2,5.2),C(110,60,50),Enum.Material.Slate) for _,x in {-10,10} do pp(V(.8,12,.8),V(x,6,1.6),C(236,230,216),Enum.Material.Wood) end
for _,s in {-1,1} do pp(V(5.4,.3,.3),V(s*7.2,3.1,1.6),C(236,230,216)) for i=0,5 do pp(V(.2,2.8,.2),V(s*(4.8+i*.95),1.6,1.6),C(236,230,216)) end pp(V(4,4.6,.3),V(s*7,6.3,10),C(236,230,216)) local w=pp(V(3.5,4.1,.2),V(s*7,6.3,9.85),C(255,190,100),Enum.Material.Neon) w.Name="pwin" pp(V(.2,4.1,.3),V(s*7,6.3,9.8),C(236,230,216)) pp(V(3.5,.2,.3),V(s*7,6.3,9.8),C(236,230,216)) end
local pl2=pp(V(.9,1.2,.9),V(3.7,8.2,9.2),C(255,205,130),Enum.Material.Neon) pl2.Name="lampC" light(pl2,C(255,190,110),24,1.4)
pp(V(1.6,1.4,1.6),V(8.6,.7,3.6),C(230,120,30),SM,Enum.PartType.Ball) pp(V(1.1,1,1.1),V(7.4,.5,3.2),C(240,140,40),SM,Enum.PartType.Ball) pp(V(3.6,.12,2),V(0,.06,7.6),C(110,92,60),Enum.Material.Fabric)
for i=0,8 do local z=-22+i*3.3 local y=z>-.9 and .03 or -.93 for k=-1,1,2 do local f=part(p,V(.55,.05,1.15),PO*CF(k*.55,y,z+(k>0 and 1.6 or 0)),C(44,32,26),Enum.Material.Mud or SM) f.Name="print" part(p,V(.5,.05,.4),PO*CF(k*.55,y,z+(k>0 and 1.6 or 0)-.85),C(44,32,26)).Name="print" end end

-- TOWN round the porch ------------------------------------------------
local BR,SL,GL,ME,CO,GR,NE=Enum.Material.Brick,Enum.Material.Slate,Enum.Material.Glass,Enum.Material.Metal,Enum.Material.Concrete,Enum.Material.Grass,Enum.Material.Neon local BALL,CYL=Enum.PartType.Ball,Enum.PartType.Cylinder
local tw=model("town",S) local function tp(s2,q,c,m2,sh2) return part(tw,s2,PO*(typeof(q)=="Vector3" and CF(q) or q),c,m2,sh2) end
local function wedge(m3,s2,cf,c,mt) local x=Instance.new("WedgePart") x.Anchored=true x.CanCollide=false x.Size=s2 x.CFrame=cf x.Color=c x.Material=mt or SL x.Parent=m3 return x end
local r2=Random.new(11)
local function tree(x,z,h2,c) tp(V(h2,1.3,1.3),CF(x,h2/2-1,z)*A(0,0,math.pi/2),C(86,58,40),Enum.Material.Wood,CYL) for k=1,6 do local a=k/6*6.28 local r=h2*.3 tp(V(1,1,1)*h2*r2:NextNumber(.5,.68),V(x+math.cos(a)*r*.75,h2+r2:NextNumber(-.5,2),z+math.sin(a)*r*.75),c:Lerp(C(20,40,30),r2:NextNumber(0,.3)),GR,BALL) end tp(V(1,1,1)*h2*.7,V(x,h2+2.4,z),c,GR,BALL) end
local function bush(x,z,k,c) for q=1,4 do tp(V(1,.85,1)*k*r2:NextNumber(.8,1.2),V(x+r2:NextNumber(-k,k)*.7,-.5+k*.2,z+r2:NextNumber(-.5,.5)),c:Lerp(C(20,50,30),r2:NextNumber(0,.35)),GR,BALL) end end
local function lampost(x,z) tp(V(.5,13,.5),V(x,5.5,z),C(46,48,56),ME) tp(V(1.1,1,1.1),V(x,-.6,z),C(46,48,56),ME) tp(V(.4,.4,3),V(x,12,z+1.3),C(46,48,56),ME) local b=tp(V(1.2,.8,1.4),V(x,11.6,z+2.6),C(255,214,150),NE) b.Name="street" local l=Instance.new("PointLight") l.Color=C(255,196,120) l.Range=30 l.Brightness=1.1 l.Parent=b end
-- house: o=ground centre, f=+1 front looks +Z / -1 front looks -Z
local function house(x,z,f,wall,roof,dead) local O2=PO*CF(x,-1.1,z)*A(0,f==1 and math.pi or 0,0) local function q(s2,p2,c,m2,sh2) return part(tw,s2,O2*(typeof(p2)=="Vector3" and CF(p2) or p2),c,m2,sh2) end
 q(V(24,18,18),V(0,9,0),wall,Enum.Material.WoodPlanks) q(V(25,1.4,19),V(0,.7,0),C(120,112,108),BR) q(V(25,.6,19),V(0,9.4,0),C(236,230,216))
 for _,sx in {-1,1} do wedge(tw,V(20.4,8,13.2),O2*CF(sx*6.5,22,0)*A(0,sx*math.pi/2,0),roof) end q(V(2.6,8,2.6),V(6.5,24,3),C(140,78,66),BR) q(V(3.1,.6,3.1),V(6.5,28,3),C(90,84,84),CO)
 q(V(4.4,8,.4),V(0,4.8,-9.1),dead and C(70,58,52) or C(120,60,44),Enum.Material.Wood) q(V(5.4,8.8,.2),V(0,4.9,-9),C(236,230,216)) q(V(.4,.4,.4),V(1.5,4.6,-9.5),C(230,180,70),ME,BALL)
 q(V(8,.5,4),V(0,10,-10.6),roof,SL) for _,sx in {-3.6,3.6} do q(V(.5,9,.5),V(sx,5.4,-12.2),C(236,230,216)) end q(V(8,.8,4),V(0,.5,-10.8),C(130,122,116),CO)
 for _,w2 in {{-7.6,5.2},{7.6,5.2},{-7.6,13.6},{0,13.8},{7.6,13.6}} do q(V(4.6,5,.2),V(w2[1],w2[2],-9.05),C(236,230,216)) local g2=q(V(3.8,4.2,.2),V(w2[1],w2[2],-9.15),dead and C(16,18,28) or C(196,122,52),dead and SM or NE) g2.Name=dead and "dwin" or "hwin" q(V(.2,4.2,.2),V(w2[1],w2[2],-9.25),C(236,230,216)) q(V(3.8,.2,.2),V(w2[1],w2[2],-9.25),C(236,230,216))
  if dead then for k=-1,1,2 do q(V(5.2,.7,.2),CF(w2[1],w2[2]+k*.7,-9.4)*A(0,0,k*.35),C(112,82,58),WP) end else for k=-1,1,2 do q(V(1.1,5,.15),V(w2[1]+k*2.9,w2[2],-9.1),roof,Enum.Material.Wood) end q(V(4.4,.7,.9),V(w2[1],w2[2]-2.8,-9.6),C(112,72,46),Enum.Material.Wood) for k=-2,2 do q(V(.7,.7,.7),V(w2[1]+k*.8,w2[2]-2.2,-9.7),fc[(k+3)%5+1],SM,BALL) end end end
 if dead then for k=-1,1,2 do q(V(6.4,.8,.2),CF(0,5+k*1.3,-9.5)*A(0,0,k*.4),C(112,82,58),WP) end end end
house(-34,-78,1,C(166,176,190),C(70,80,104)) house(0,-80,1,C(112,106,104),C(52,48,54),true) house(34,-78,1,C(206,176,140),C(120,66,54)) house(-68,-80,1,C(196,150,140),C(86,60,70)) house(68,-80,1,C(150,180,160),C(60,84,80))
house(-48,18,-1,C(186,196,170),C(92,70,64)) house(48,18,-1,C(176,166,196),C(72,66,96))
-- our own roof and upper floor
wedge(tw,V(12,9,23),PO*CF(-11.5,23.4,14)*A(0,-math.pi/2,0),C(110,60,50)) wedge(tw,V(12,9,23),PO*CF(11.5,23.4,14)*A(0,math.pi/2,0),C(110,60,50)) tp(V(45,.8,1.6),V(0,18.8,10),C(236,230,216))
for _,x in {-12,0,12} do tp(V(5,4.6,.3),V(x,15.6,10),C(236,230,216)) local g2=tp(V(4.2,3.8,.2),V(x,15.6,9.85),C(196,122,52),NE) g2.Name="hwin" tp(V(.2,3.8,.3),V(x,15.6,9.8),C(236,230,216)) tp(V(4.2,.2,.3),V(x,15.6,9.8),C(236,230,216)) end
-- road, pavements, fence, letterbox, hedges, cars
tp(V(300,.3,16),V(0,-1.05,-50),C(58,60,68),Enum.Material.Asphalt) for i=-14,14 do tp(V(5,.05,.6),V(i*10,-.87,-50),C(236,214,130)) end for _,z in {-39.5,-60.5} do tp(V(300,.6,5),V(0,-.95,z),C(154,150,146),CO) tp(V(300,.8,.6),V(0,-.85,z+(z>-50 and -2.6 or 2.6)),C(182,178,172),CO) end
for i=-26,26 do if math.abs(i)>1 then tp(V(.9,3.6,.25),V(i*1.7,.7,-35),C(240,236,228),Enum.Material.Wood) tp(CF and V(.64,.64,.24),CF(i*1.7,2.5,-35)*A(0,0,math.pi/4),C(240,236,228),Enum.Material.Wood) end end for _,s2 in {-1,1} do for _,y in {-.1,1.5} do tp(V(41,.4,.2),V(s2*24,y,-34.8),C(226,222,212),Enum.Material.Wood) end end
tp(V(.4,4,.4),V(5,1,-37),C(110,74,48),Enum.Material.Wood) tp(V(1.3,1.3,2.2),V(5,3.4,-37),C(60,96,168),ME) tp(V(.15,1,.5),V(5.75,4,-36.6),C(220,50,50))
for i=0,13 do bush(-21+i*1.55*(i<7 and 1 or 1)+(i>6 and 21 or 0),1,1.7,C(62,116,62)) end for i=0,22 do local s2=i%2==0 and 1 or -1 tp(V(.5,.5,.5),V(s2*(3.9+(i%3)*.4),-.5+(i%4)*.12,-3-i*1.35),fc[i%5+1],SM,BALL) tp(V(.1,.7,.1),V(s2*(3.9+(i%3)*.4),-.8,-3-i*1.35),C(60,120,50)) end
tree(-17,-16,11,C(78,132,66)) tree(19,-20,13,C(196,118,50)) tree(-26,-30,9,C(206,144,60)) tree(30,-6,12,C(70,122,70)) tree(-52,-64,12,C(74,120,66)) tree(17,-66,10,C(190,104,48)) tree(-16,-64,9,C(82,126,70)) tree(52,-66,12,C(200,140,60)) tree(-28,34,17,C(60,104,62)) tree(27,36,18,C(66,110,64))
for _,x in {-22,12,46,-56} do lampost(x,-41) end
for _,q in {{-30,C(200,64,60)},{26,C(70,130,190)}} do local x,c=q[1],q[2] tp(V(12,2.6,5.6),V(x,.8,-45),c,ME) tp(V(6.4,2.2,5),V(x-.4,3,-45),C(40,54,72),GL) tp(V(5.6,.4,5),V(x-.4,4.2,-45),c,ME) for _,a in {-3.8,3.8} do for _,z in {-2.7,2.7} do tp(V(.8,2.2,2.2),CF(x+a,-.1,-45+z)*A(0,math.pi/2,0),C(26,26,30),Enum.Material.Rubber,CYL) end end tp(V(.2,.6,1),V(x+6,1.2,-43.2),C(255,240,200),NE) tp(V(.2,.6,1),V(x+6,1.2,-46.8),C(255,240,200),NE) end
for i=1,9 do local x=-200+i*42 tp(V(90,46+i%3*14,60),V(x,-10,-210-i%2*26),C(58,88,84):Lerp(C(80,96,120),i%3*.3),GR,BALL) end
-- swing, pumpkins, porch chair
tp(V(4.4,.3,1.8),V(-7,1.4,6),C(150,100,60),WP) tp(V(4.4,1.8,.25),V(-7,2.6,6.9),C(150,100,60),WP) for _,x in {-9,-5} do tp(V(.12,9.4,.12),V(x,6.6,6),C(180,180,186),ME) end
for i,x in {-3.6,3.6} do tp(V(1.3,1.1,1.3),V(x,.6,1.7),C(232,124,34),SM,BALL) tp(V(.2,.4,.2),V(x,1.25,1.7),C(80,110,50)) end
for i=0,13 do local x=-10+i*1.54 local b=tp(V(.34,.34,.34),V(x,11.3-.5*math.sin(i%4/4*math.pi),.6),({C(255,170,80),C(200,120,255),C(120,230,150)})[i%3+1],NE,BALL) end
for i=1,22 do local l=part(F,V(.42,.05,.3),CF(0,-300,0),({C(214,120,44),C(196,76,40),C(230,176,70)})[i%3+1]) l.Name="leaf"..i end
-- extra hallway detail
for i=-3,1 do hp(V(18,.6,.6),V(0,13.7,i*4),C(96,60,38),Enum.Material.Wood) end for _,s2 in {-1,1} do hp(V(.3,3.4,34),V(s2*8.8,1.7,-6),C(222,212,196),Enum.Material.Wood) hp(V(.5,.3,34),V(s2*8.75,3.5,-6),C(236,228,214),Enum.Material.Wood)
 hp(V(.3,8.6,4.6),V(s2*8.7,4.3,2.6),C(236,228,214),Enum.Material.Wood) hp(V(.3,8,3.8),V(s2*8.6,4,2.6),C(116,76,50),Enum.Material.Wood) hp(V(.4,.4,.4),V(s2*8.35,4.1,1.2),C(230,180,70),ME,BALL)
 for k=0,2 do hp(V(.2,2.6,2.2),V(s2*8.8,8,-3-k*4),C(70,42,26),Enum.Material.Wood) hp(V(.2,2.1,1.7),V(s2*8.7,8,-3-k*4),fc[k+1]:Lerp(C(60,70,90),.45)) hp(V(.2,.7,.7),V(s2*8.6,8.2,-3-k*4),C(236,200,160)) end end
hp(V(1.4,2.4,1.4),V(3.3,1.2,9.1),C(70,84,110),ME) for i=0,2 do hp(V(.16,3.4,.16),CF(3+i*.3,3,9.1)*A(0,0,(i-1)*.12),fc[i+1]) end hp(V(3.6,.25,1.2),V(-6.5,.9,9),WD2,Enum.Material.Wood)
-- LIVING ROOM (900,300,0) and KITCHEN (1100,300,0)
local function roomset(nm,x0,wall,floor) local m3=model(nm,S) local O3=CF(x0,300,0) local function q(s2,p2,c,mt,sh2) return part(m3,s2,O3*(typeof(p2)=="Vector3" and CF(p2) or p2),c,mt,sh2) end
 q(V(34,1,30),V(0,-.5,-1),floor,WP) q(V(34,16,1),V(0,8,12),wall) for _,s2 in {-1,1} do q(V(1,16,30),V(s2*17,8,-1),wall:Lerp(C(0,0,0),.08)) end q(V(34,1,30),V(0,16,-1),C(226,220,208)) q(V(33,1,.4),V(0,.5,11.4),WH,Enum.Material.Wood) q(V(33,.7,.5),V(0,15,11.3),WH,Enum.Material.Wood) for i=-3,3 do q(V(.5,.5,30),V(i*5,15.4,-1),C(110,72,46),Enum.Material.Wood) end return m3,q end
local function win2(q,x,y,cc2) q(V(6.4,6.4,.3),V(x,y,11.4),WH,Enum.Material.Wood) q(V(5.6,5.6,.2),V(x,y,11.25),C(26,34,84),NE).Name="nwin" q(V(.2,5.6,.3),V(x,y,11.1),WH) q(V(5.6,.2,.3),V(x,y,11.1),WH) for _,s2 in {-1,1} do for k=0,3 do q(V(.6,8.4,.5),V(x+s2*(2.4+k*.55),y-.4,10.9+(k%2)*.2),cc2,Enum.Material.Fabric) end end q(V(9,.3,.3),V(x,y+3.9,10.8),C(120,84,54),Enum.Material.Wood) end
local lv,lq=roomset("live",900,C(150,112,98),C(132,84,52)) win2(lq,-9,8.6,C(150,46,52))
lq(V(20,.12,13),V(0,.06,-1),C(196,150,96),Enum.Material.Fabric) lq(V(18,.14,11),V(0,.07,-1),C(150,60,56),Enum.Material.Fabric) lq(V(13,.16,7),V(0,.08,-1),C(212,170,112),Enum.Material.Fabric)
local CU=C(70,104,130) lq(V(13,1.6,4.4),V(0,1.2,4),CU,Enum.Material.Fabric) lq(V(13,3.8,1.4),V(0,3,6.4),CU,Enum.Material.Fabric) for _,s2 in {-1,1} do lq(V(1.5,3.2,5),V(s2*7,1.8,4.2),CU:Lerp(C(255,255,255),.08),Enum.Material.Fabric) lq(V(5.8,.7,4),V(s2*3.1,2.2,3.8),CU:Lerp(C(255,255,255),.16),Enum.Material.Fabric) lq(V(2,2,.7),CF(s2*5.2,3.3,5.3)*A(.2,0,s2*.2),s2==1 and C(236,170,70) or C(220,90,80),Enum.Material.Fabric) end
lq(V(9,10,2),V(9.4,5,10.9),C(150,84,70),BR) lq(V(10,.7,2.8),V(9.4,7.2,10.5),C(98,62,40),Enum.Material.Wood) lq(V(4.6,4.2,.6),V(9.4,2.6,9.8),C(30,22,22)) for i=0,5 do local f2=lq(V(.9,1.6+(i%3)*.5,.5),CF(8+i*.56,1.7,9.5)*A(0,0,(i%2-.5)*.3),({C(255,150,40),C(255,210,90),C(255,100,40)})[i%3+1],NE) f2.Name="fire" end local fl=lq(V(.2,.2,.2),V(9.4,3,7.6),C(255,160,70)) fl.Transparency=1 light(fl,C(255,150,70),26,1.1)
for i,x in {6.6,8.2,11.2,12.4} do lq(V(.9,1.1+(i%2)*.7,.3),V(x,8.2,10.2),C(80,52,34),Enum.Material.Wood) lq(V(.6,.7+(i%2)*.7,.1),V(x,8.2,10),fc[i]) end
lq(V(.3,7.4,.3),V(-15,3.7,8.8),C(60,50,46),ME) local fl2=lq(V(2.4,1.8,2.4),V(-15,8,8.8),C(255,212,150),NE) light(fl2,C(255,190,120),26,1) lq(V(5,.4,2.8),V(0,1.6,-2.4),C(120,76,46),Enum.Material.Wood) for _,x in {-2,2} do lq(V(.4,1.5,.4),V(x,.8,-2.4),C(96,60,38)) end lq(V(.6,.6,.6),V(2,2.1,-2),C(90,130,170)) lq(V(1.8,.2,1.2),CF(-1,1.9,-2.4)*A(0,.4,0),C(200,60,60))
lq(V(2.4,2.2,2.4),V(-14.4,1.1,3),C(206,120,80)) for i=0,9 do local a=i/10*6.28 lq(V(.3,4.4,1),CF(-14.4,4,3)*A(0,a,0)*A(.5,0,0)*CF(0,1,0),C(60,136,76)) end
for i,x in {-2.6,.4,3.2} do lq(V(2.4,2.8,.2),CF(x,10.6-(i%2)*.6,11.4),C(84,54,36),Enum.Material.Wood) lq(V(2,2.4,.1),V(x,10.6-(i%2)*.6,11.25),({C(170,200,220),C(230,190,150),C(180,210,160)})[i]) end
local kt,kq=roomset("kitch",1100,C(190,196,160),C(158,118,82)) win2(kq,0,9.4,C(230,180,90))
kq(V(33,3.4,3),V(0,1.7,10),C(92,124,118),Enum.Material.Wood) kq(V(33,.4,3.4),V(0,3.6,9.9),C(232,226,214),Enum.Material.Marble) for i=-5,5 do kq(V(2.6,2.5,.1),V(i*2.95,1.7,8.45),C(110,144,136),Enum.Material.Wood) kq(V(.2,.5,.2),V(i*2.95+.9,2.3,8.3),C(230,190,90),ME) end for _,x in {-11,-7.8,7.8} do kq(V(3,4.4,1.8),V(x,12,10.6),C(92,124,118),Enum.Material.Wood) kq(V(2.4,3.8,.1),V(x,12,9.65),C(110,144,136),Enum.Material.Wood) end
kq(V(5,10.6,3.6),V(13.4,5.3,9.8),C(226,232,236),ME) kq(V(.25,3,.3),V(11.4,7.6,7.8),C(130,136,142),ME) kq(V(5.02,.12,3.7),V(13.4,5.6,9.75),C(150,156,160)) for i=1,5 do kq(V(.8,.9,.08),CF(12.4+i%3*.9,6.6+i%4*.9,7.96)*A(0,0,i*.3),fc[i]) end
kq(V(4,.2,2.6),V(-5,3.9,9.7),C(40,40,46),ME) kq(V(1.6,1.6,1.6),V(-5.6,4.8,9.8),C(210,70,60),ME,BALL) for i=0,3 do kq(V(.8,1.2-(i%2)*.3,.8),V(4+i*1.1,4.4,10),fc[i+1]) end kq(V(16,1.6,.1),V(0,4.8,11.4),C(240,236,226)) for i=-7,7 do kq(V(.08,1.6,.12),V(i*1.07,4.8,11.38),C(200,196,186)) end
kq(V(13,.5,5.4),V(0,3,1),C(136,86,52),WP) for _,x in {-5.6,5.6} do for _,z in {-1,3} do kq(V(.6,2.9,.6),V(x,1.4,z),C(112,70,42),Enum.Material.Wood) end end kq(V(4,.06,5.5),V(0,3.28,1),C(206,70,64),Enum.Material.Fabric)
for _,x in {-4,-1.3,1.3,4} do kq(V(.12,1.9,1.9),CF(x,3.34,0)*A(0,0,math.pi/2),WH,SM,CYL) kq(V(.8,.5,.8),V(x-.2,3.6,0),C(190,120,64),SM,BALL) kq(V(.5,.4,.5),V(x+.4,3.55,.2),C(96,170,80),SM,BALL) kq(V(.6,.9,.6),V(x+1,3.7,.8),C(150,200,230),GL) end kq(V(1.4,1.3,1.4),V(0,3.9,2.4),C(230,160,60),SM,BALL)
kq(V(.12,4.6,.12),V(0,13.6,1),C(50,46,46)) local kl=kq(V(2.6,1,2.6),V(0,11,1),C(255,220,160),NE) light(kl,C(255,204,140),30,1.2)
local ky=model("keys") ky.PrimaryPart=part(ky,V(.12,.8,.8),CF()*A(0,math.pi/2,0),C(236,190,80),ME,CYL) for k=-1,1 do part(ky,V(.16,1,.1),CF(0,-.75,0)*A(0,0,k*.4)*CF(0,-.1,0),C(236,190,80),ME) part(ky,V(.34,.16,.1),CF(0,-.75,0)*A(0,0,k*.4)*CF(.12,-.5,0),C(236,190,80),ME) end
local kb=model("knob") kb.PrimaryPart=part(kb,V(.8,.8,.5),CF(),C(240,190,80),ME,BALL) part(kb,V(1.5,.34,.3),CF(-.6,0,-.2),C(240,190,80),ME) part(kb,V(.3,1.5,.14),CF(0,0,.35),C(200,150,60),ME)
for _,h2 in {F.Shade} do local q=Instance.new("Highlight") q.FillTransparency=1 q.OutlineColor=C(120,140,235) q.OutlineTransparency=.35 q.DepthMode=Enum.HighlightDepthMode.Occluded q.Parent=h2 end
for _,q in {{V(-70,150,330),34},{V(70,215,-400),40}} do tp(V(1,1,1)*q[2],q[1],C(236,232,205),NE,BALL).Name="moonb" end for i=1,150 do local a=r2:NextNumber(0,6.28) tp(V(1,1,1)*r2:NextNumber(.9,2.2),V(math.cos(a)*420,r2:NextNumber(70,330),math.sin(a)*420),C(210,220,255),NE,BALL).Name="moonb" end
-- confetti and flat shadow
for i=1,40 do part(F,V(.26,.26,.05),CF(0,-300,0),fc[i%5+1]).Name="conf"..i end
local sh=model("shad") sh.PrimaryPart=part(sh,V(2,.03,2.2),CF(),C(10,8,12)) part(sh,V(4,.03,2),CF(0,.001,0),C(10,8,12)) part(sh,V(2,.03,2.2),CF(0,.001,-2),C(10,8,12)) part(sh,V(1.4,.03,1.3),CF(0,.002,1.7),C(10,8,12)) part(sh,V(2,.03,.9),CF(0,.002,2),C(10,8,12))
return table.concat(rep," ")
