import sys,os,json; sys.path.insert(0,os.environ['OUT']); import lib; from lib import *
A=sys.argv[sys.argv.index('--')+1:]; sc=lib.start(); C=lib.STR; pi=math.pi; R=random.Random(21); O=lib.O
# ---------- materials
SK=[mat('sk0',(.9,.58,.42),.7,sss=.08),mat('sk1',(.36,.19,.11),.7,sss=.06),mat('sk2',(.8,.46,.3),.7,sss=.08),mat('sk3',(.62,.36,.21),.7,sss=.08)]
SH=[mat(f'sh{i}',c,.9,.3,14) for i,c in enumerate([(.1,.3,.55),(.6,.14,.1),(.12,.42,.25),(.75,.72,.66),(.16,.5,.52),(.7,.35,.12)])]; PT=[mat(f'pt{i}',c,.9,.3,14) for i,c in enumerate([(.06,.08,.2),(.2,.13,.08),(.12,.13,.15)])]
yel=mat('yel',(1,.62,.03),.9,.3,14); pur=mat('pur',(.2,.035,.5),.75,.25,16); pdk=mat('pdk',(.06,.015,.16),.7,.25,16); white=mat('white',(.92,.9,.86),.8,.15,16,var=.05); black=mat('black',(.03,.025,.035),.45); gold=mat('gold',(.95,.58,.12),.28,metal=.9); iron=mat('iron',(.09,.1,.12),.5,metal=.6); orange=mat('orange',(1,.36,.02),.6); red=mat('red',(.72,.05,.04),.6); pink=mat('pink',(1,.42,.58),.6); mint=mat('mint',(.45,.88,.72),.5); cream=mat('cream',(.98,.86,.62),.6); cone=mat('cone',(.8,.45,.16),.8,.5,6); tire=mat('tire',(.03,.03,.035),.9)
wood=mat('wood',(.36,.17,.08),.65,.35,1.4,(6,6,1),.35); stuc=[mat(f'stuc{i}',c,.95,.45,1.6,(1,1,1),.14) for i,c in enumerate([(.72,.52,.3),(.68,.34,.22),(.42,.52,.52),(.76,.64,.46),(.64,.42,.38),(.42,.5,.34)])]; roofs=[mat(f'roof{i}',c,.85,.9,1.3,(1,5,1),.32) for i,c in enumerate([(.6,.2,.09),(.45,.13,.08),(.24,.3,.36),(.66,.32,.12)])]; stone=mat('stone',(.6,.55,.48),.9,.8,.7,(1,1,1.6),.18,'vor'); trim=mat('trim',(.93,.88,.76),.8); shut=[mat(f'shut{i}',c,.75,.2,6) for i,c in enumerate([(.1,.32,.4),(.5,.1,.08),(.14,.34,.16)])]; brick=mat('brick',(.5,.2,.13),.9,.8,2.2,(1,1,2.4),.25)
lit=mat('lit',(1,.62,.22),emit=1.8); glass=mat('glass',(.16,.28,.4),.12); leaf=mat('leaf',(.16,.36,.07),.9,1,2.4,var=.45); leaf2=mat('leaf2',(.62,.32,.05),.9,1,2.4,var=.45); hedge=mat('hedge',(.09,.27,.07),.95,1,5,var=.4); rock=mat('rock',(.42,.35,.31),.9,1,.12,(1,1,.5),.4); grass=mat('grass',(.2,.36,.07),.95,.7,.35,var=.35); cloudm=mat('cloud',(1,.72,.58),1,sss=.2)
hairs=[mat('h0',(.62,.16,.03),.7,.4,9,(4,4,1)),mat('h1',(.03,.022,.03),.6,.3,8),mat('h2',(.3,.12,.04),.7,.4,9,(4,4,1)),mat('h3',(.85,.6,.2),.7,.4,9,(4,4,1)),mat('h4',(.6,.6,.62),.8,.4,9)]
# paving: small stones, with lighter rings and spokes that match the town plan
pave=mat('pave',(.56,.47,.4),.85,1,1.4,(1,1,1),.12,'vor')
OCC=[]   # (x,y,r,name) everything standing on the ground
def free(x,y,r): return all((x-a)**2+(y-b)**2>(r+c)**2 for a,b,c,_ in OCC)
def take(x,y,r,n): assert free(x,y,r),f'overlap {n} {x:.1f},{y:.1f}'; OCC.append((x,y,r,n))
def bakeroot(root,name):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); new=[]
    for o in allof(root):
        if o.type in('MESH','CURVE') and not o.hide_render: m=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg); (m.uv_layers[0] if m.uv_layers else m.uv_layers.new()).name='UVMap'; q=bpy.data.objects.new('t',m); q.matrix_world=o.matrix_world.copy(); C.objects.link(q); new.append(q)
    with bpy.context.temp_override(active_object=new[0],selected_editable_objects=new,selected_objects=new,object=new[0]): bpy.ops.object.join()
    o=new[0]; m=o.data; m.transform(o.matrix_world); m.name=name; bpy.data.objects.remove(o); return m
def kill(root): [bpy.data.objects.remove(o) for o in allof(root)[::-1]]
def inst(me,x,y,rot=0,z=0,s=1,n='i'): o=bpy.data.objects.new(n,me); C.objects.link(o); o.location=(x,y,z); o.rotation_euler=(0,0,rot); o.scale=(s,s,s) if not hasattr(s,'__len__') else s; o.color=(1,1,1,0); return o
# ---------- building kinds: detailed on all four sides, then baked to one mesh each
def building(i):
    W_=[9,10.5,9.5,11,10,9][i%6]; D=9; F=[2,3,2,3,4,3][i%6]; fh=4.1; H=F*fh+.6; q=empty(C,(0,0,0)); st=stuc[i%6]; rf=roofs[i%4]; sh=shut[i%3]; B=lambda l,s,m,b=.05,r=(0,0,0):box(C,l,s,m,b,r,q,seg=2)
    B((0,0,H/2),(W_,D,H),st,.08); B((0,0,.45),(W_+.35,D+.35,.9),stone,.08)
    for f in range(1,F): B((0,0,f*fh+.55),(W_+.3,D+.3,.28),trim,.06)
    B((0,0,H),(W_+.7,D+.7,.4),trim,.08)
    for sx in(-1,1):
        for sy in(-1,1): B((sx*(W_/2-.12),sy*(D/2-.12),H/2),(.55,.55,H-.2),trim if i%2 else wood,.06)
    if i%6!=4: # pitched roof
        rh=W_*.5; a,b=W_/2+.75,D/2+.75; me=bpy.data.meshes.new('rf'); me.from_pydata([(-a,-b,H+.1),(a,-b,H+.1),(0,-b,H+rh),(-a,b,H+.1),(a,b,H+.1),(0,b,H+rh)],[],[(0,2,5,3),(1,4,5,2)]); o=obj('rf',me,C,rf,par=q); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.4
        a-=.7; g=bpy.data.meshes.new('g'); g.from_pydata([(-a,y,z) if k==0 else (a,y,z) if k==1 else (0,y,H+rh*.93) for y in (-D/2,D/2) for k,z in ((0,H+.1),(1,H+.1),(2,0))],[],[(0,1,2),(4,3,5)]); obj('g',g,C,st,par=q); cyl(C,(0,-D/2-.12,H+rh*.36),(0,-D/2+.1,H+rh*.36),.72,.72,trim,q,20); cyl(C,(0,-D/2-.18,H+rh*.36),(0,-D/2,H+rh*.36),.5,.5,lit,q,20)
        B((W_*.27,D*.18,H+rh*.62),(1.15,1.15,rh*1.05),brick,.06); B((W_*.27,D*.18,H+rh*1.15),(1.4,1.4,.25),trim,.05)
    else: # flat roof with a terrace
        for s in (-1,1): B((s*(W_/2+.05),0,H+.65),(.35,D+.45,.95),trim,.06); B((0,s*(D/2+.05),H+.65),(W_-.3,.35,.95),trim,.06)
        for k in range(5): ball(C,(-W_/2+1.4+k*1.7,D/2-1.2,H+.9),.75,hedge,(1,1,.9),q,12)
        B((1.4,-.6,H+1.4),(3,3,2.4),st,.06); B((1.4,-.6,H+2.7),(3.6,3.6,.3),rf,.06)
    def win(x,z,side):
        y=-D/2; r=[0,pi/2,pi,-pi/2][side]; w=W_ if side%2==0 else D; d=D if side%2==0 else W_; P=lambda l,s,m,b=.03:box(C,(l[0]*math.cos(r)-l[1]*math.sin(r),l[0]*math.sin(r)+l[1]*math.cos(r),l[2]),s,m,b,(0,0,r),q,seg=1); y=-d/2; on=(int(x*3)+int(z)+side+i)%3!=0
        P((x,y-.06,z),(1.55,.22,2.1),lit if on else glass); P((x,y-.17,z),(.11,.12,2.1),trim,.01); P((x,y-.17,z+.15),(1.55,.12,.11),trim,.01); P((x,y-.13,z+1.17),(1.95,.3,.24),trim); P((x,y-.2,z-1.17),(2.0,.45,.22),trim)
        if side==0:
            for s in(-1,1): P((x+s*1.12,y-.12,z),(.55,.14,2.1),sh)
            if (int(z*2)+int(x))%2==0: P((x,y-.42,z-.95),(1.7,.42,.36),wood); [ball(C,(x-.6+.3*k,y-.45,z-.68),.2,[pink,red,yel][k%3],(1,1,.8),q,8) for k in range(5)]
    n=3 if W_>9.5 else 2
    for f in range(F):
        for side in range(4):
            w=W_ if side%2==0 else D; k=n if side%2==0 else 2
            for j in range(k):
                x=(j-(k-1)/2)*(w-1.6)/k
                if f==0 and side==0: continue
                win(x,f*fh+2.75,side)
    # ground floor front: door, shop window, striped awning
    dx=-W_*.27; B((dx,-D/2-.12,1.95),(1.9,.3,3.1),wood,.05); B((dx,-D/2-.1,3.65),(2.4,.45,.35),trim,.05); B((dx,-D/2-.6,.2),(2.4,1.1,.4),stone,.06); ball(C,(dx+.6,-D/2-.33,1.9),.11,gold,par=q,seg=10)
    sx=W_*.17; sw=W_*.5; B((sx,-D/2-.05,2.1),(sw,.24,2.2),lit,.03); [B((sx-sw/2+sw*k/3,-D/2-.18,2.1),(.14,.16,2.3),trim,.02) for k in range(4)]; B((sx,-D/2-.2,.85),(sw+.3,.5,.3),trim,.05)
    aw=[red,mint,pdk,orange,SH[0],SH[2]][i%6]; ns=8
    for k in range(ns): B((sx-sw/2-.2+(sw+.4)*(k+.5)/ns,-D/2-.92,3.45),((sw+.4)/ns-.004,1.7,.12),aw if k%2 else white,.01,(.42,0,0))
    m=bakeroot(q,f'bld{i}'); kill(q); return m,W_,D
BL=[building(i) for i in range(12)]
# ---------- trees, lamps, stalls, boats
def treemesh(k):
    q=empty(C); cyl(C,(0,0,-.3),(.1,0,4.2),.5,.32,wood,q,10); lf=leaf if k<2 else leaf2
    for j,(x,y,z,s) in enumerate(((0,0,4.4,2.0),(.7,.4,5.6,1.6),(-.6,-.3,5.9,1.5),(0,0,7.0,1.15))): o=npz(C,f'cl{(j+k)%3}',lf,par=q); o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(lf); o.location=(x,y,z); o.scale=(s*.8,s*1.25,s*1.1); o.rotation_euler=(0,0,j*1.3+k)
    m=bakeroot(q,f'tree{k}'); kill(q); return m
TR=[treemesh(k) for k in range(3)]
def lampmesh():
    q=empty(C); cyl(C,(0,0,0),(0,0,.7),.42,.3,iron,q,12); cyl(C,(0,0,.6),(0,0,6),.13,.1,iron,q,10); box(C,(0,0,6.6),(.66,.66,.95),lit,.05,par=q); [box(C,(a*.35,b*.35,6.6),(.08,.08,1.05),iron,.01,par=q) for a in(-1,1) for b in(-1,1)]; cyl(C,(0,0,7.1),(0,0,7.7),.62,.06,iron,q,4); m=bakeroot(q,'lampm'); kill(q); return m
LM=lampmesh()
def stall(k):
    q=empty(C); B=lambda l,s,m,b=.04,r=(0,0,0):box(C,l,s,m,b,r,q,seg=2); B((0,0,.75),(4.4,1.8,1.5),wood,.06); [cyl(C,(a*2.1,b*.95,0),(a*2.1,b*.95,4 if b>0 else 3.4),.09,.09,wood,q,8) for a in(-1,1) for b in(-1,1)]; c=[red,mint,orange,SH[0]][k]
    for j in range(8): B((-2.1+.6*j,0,3.95),(.594,2.8,.1),c if j%2 else white,.01,(.22,0,0))
    for a in range(3): B((-1.4+1.4*a,-.1,1.62),(1.2,1.3,.22),cream,.03); [ball(C,(-1.4+1.4*a+x,-.1+y,1.86),.2,[red,orange,leaf,yel][(a+k)%4],par=q,seg=8) for x in(-.36,0,.36) for y in(-.36,0,.36)]
    m=bakeroot(q,f'stall{k}'); kill(q); return m
ST=[stall(k) for k in range(4)]
def boat():
    q=empty(C); box(C,(0,0,.6),(9,3.2,2),wood,.9,par=q,seg=5); box(C,(0,0,1.65),(8.4,2.5,.15),cream,.05,par=q); cyl(C,(0,0,1),(0,0,13),.2,.12,wood,q,8); g=bpy.data.meshes.new('sl'); g.from_pydata([(.3,.05,2.8),(4.4,.5,3),(.3,.05,12.4),(-.3,.05,3.2),(-3.8,.4,3.2),(-.3,.05,11)],[],[(0,1,2),(3,5,4)]); o=obj('sl',g,C,white,par=q); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.06; m=bakeroot(q,'boat'); kill(q); return m
BT=boat()
# ---------- the ground: town disc, coast on the west side, hills all round
COAST=-92
n=230; xs=np.linspace(-520,620,n); ys=np.linspace(-560,560,n); X,Y=np.meshgrid(xs,ys,indexing='ij'); r=np.hypot(X,Y); hill=np.clip((r-262)/170,0,1.6)**1.6*46*(1+.45*np.sin(X*.021+1)*np.sin(Y*.017)+.25*np.sin(X*.05)*np.sin(Y*.043+2)); land=np.clip((X-COAST-12)/9,-1,1); Z=np.where(X<COAST+14,np.minimum(hill,3)*0,hill); Z=Z*np.clip((X-COAST)/160,0,1)-.15; Z=np.where(land<0,-14,Z)
me=bpy.data.meshes.new('land'); me.from_pydata(np.stack([X,Y,Z],-1).reshape(-1,3).tolist(),[],[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)]); me.shade_smooth(); LAND=obj('land',me,C,grass)
def disc(r0,r1,z,m,a0=0,a1=2*pi,k=160,n='disc'):
    P=[]; F=[]; full=abs(a1-a0-2*pi)<1e-6
    for i in range(k+1): a=a0+(a1-a0)*i/k; P+=[(r0*math.cos(a),r0*math.sin(a),z),(r1*math.cos(a),r1*math.sin(a),z)]
    F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(k)]; g=bpy.data.meshes.new(n); g.from_pydata(P,[],F); return obj(n,g,C,m)
half=math.acos(COAST/268); disc(.01,85,0,pave); disc(85,264,0,pave,-half+.1,half-.1); qx=[(COAST+3,-262),(COAST+3,262),(-40,262),(-40,-262)]
g=bpy.data.meshes.new('q'); g.from_pydata([(COAST+2,-250,-.03),(-20,-250,-.03),(-20,250,-.03),(COAST+2,250,-.03)],[],[(0,1,2,3)]); obj('quay',g,C,pave)
band=mat('band',(.78,.68,.55),.85,.6,1.1,var=.12); band2=mat('band2',(.42,.3,.25),.85,.8,.8,(1,1,1),.12,'vor')
for a,b,m in ((19,20.5,band),(39,41,band),(58.5,60.5,band),(20.6,24,band2),(0.02,5,band2),(5,6,band)): disc(a,b,.05,m)
for k in range(16):
    a=k*pi/8; g=bpy.data.meshes.new('sp'); c,s=math.cos(a),math.sin(a); g.from_pydata([(24.1*c-.45*s,24.1*s+.45*c,.05),(38.9*c-.45*s,38.9*s+.45*c,.05),(38.9*c+.45*s,38.9*s-.45*c,.05),(24.1*c+.45*s,24.1*s-.45*c,.05)],[],[(3,2,1,0)]); obj('sp',g,C,band)
box(C,(COAST+1.2,0,-5),(4.5,500,10.6),stone,.3); [box(C,(COAST+1.5,y,.75),(1.2,1.2,1),stone,.15) for y in range(-240,241,8)]
wat=bpy.data.materials.new('sea'); wat.use_nodes=True; N=wat.node_tree.nodes; L=wat.node_tree.links; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(.04,.2,.27,1); b.inputs['Roughness'].default_value=.12; tc=N.new('ShaderNodeTexCoord'); no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.22; no.inputs['Detail'].default_value=6; bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.6; L.new(tc.outputs['Object'],no.inputs[0]); L.new(no.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
g=bpy.data.meshes.new('sea'); g.from_pydata([(-2500,-2500,-4),(COAST+4,-2500,-4),(COAST+4,2500,-4),(-2500,2500,-4)],[],[(0,1,2,3)]); SEA=obj('sea',g,C,wat)
# ---------- town plan: rings of buildings with 9 streets cut through. every plot is reserved, so nothing can touch
AV=[k*pi/6 for k in range(-4,5)]; BO=[]; TREES=[]
def onstreet(x,y,hw): return any((x*math.cos(a)+y*math.sin(a))>0 and abs(-x*math.sin(a)+y*math.cos(a))<hw for a in AV)
take(-14,96,13,'clocktower')
for ri,rr in enumerate((80,101,124,147,172,197,222,247)):
    a=-pi; i=ri*5
    while a<pi:
        me,w_,d_=BL[(i*7+ri*3)%12]; st=(w_+.9)/(rr-d_/2-.8); am=a+st/2; x,y=rr*math.cos(am),rr*math.sin(am); a+=st; i+=1; rad=math.hypot(w_,d_)/2
        if x<-46 or (abs(am)<1.9 and onstreet(x,y,w_/2+4.6)): continue
        if (x+14)**2+(y-96)**2<(13+rad)**2: continue
        o=inst(me,x,y,am-pi/2+0,n='bld'); o.rotation_euler=(0,0,am-pi/2); BO.append((o,x,y,w_,d_)); OCC.append((x,y,min(w_,d_)/2,'bld'))
for a in AV:
    for rr in (91,113,136,160,185,210,235):
        for s in (-1,1):
            x,y=rr*math.cos(a)-s*3.7*math.sin(a),rr*math.sin(a)+s*3.7*math.cos(a)
            if x>-46 and free(x,y,.6): OCC.append((x,y,.6,'lamp')); inst(LM,x,y,n='lamp')
for k in range(26):
    a=k*2*pi/26+.06; x,y=55*math.cos(a),55*math.sin(a)
    if free(x,y,.8) and x>-40: take(x,y,.8,'lamp'); inst(LM,x,y,n='lamp')
for k in range(24):
    a=k*2*pi/24+.12; x,y=66*math.cos(a),66*math.sin(a)
    if x>-52 and free(x,y,1.6) and not onstreet(x,y,3): take(x,y,1.6,'tree'); inst(TR[k%3],x,y,k,s=.85,n='tree'); cyl(C,(x,y,0),(x,y,.45),1.35,1.35,stone,seg=20).name='treebase'
rn=np.random.default_rng(3); k=0
while k<900:
    a=rn.uniform(-2.0,2.0); rr=rn.uniform(272,520); x,y=rr*math.cos(a),rr*math.sin(a)
    if x<COAST+20 or x>600 or abs(y)>540: continue
    ii=np.clip(np.searchsorted(xs,x),1,n-1); jj=np.clip(np.searchsorted(ys,y),1,n-1); inst(TR[k%3],x,y,a*9,z=float(Z[ii-1:ii+1,jj-1:jj+1].min())-.3,s=float(rn.uniform(1.3,2.6)),n='far'); k+=1
for x,y,ro,s in ((-128,-40,.4,1.3),(-150,34,1.9,1.5),(-120,86,.2,1.2),(-205,-90,.9,1.6),(-240,70,2.4,1.7),(-122,-130,.1,1.3),(-310,-10,.6,2)): inst(BT,x,y,ro,z=-4.2,s=s,n='boat')
# clock tower with an open bell room
CT=empty(C,(-14,96,0)); CT.rotation_euler=(0,0,.15); B=lambda l,s,m,b=.1,r=(0,0,0):box(C,l,s,m,b,r,CT,seg=2)
B((0,0,1),(15,15,2),stone,.2); B((0,0,20),(11,11,40),stone,.2); [B((a*5.3,b*5.3,20),(1.6,1.6,40.4),trim,.12) for a in(-1,1) for b in(-1,1)]; [B((0,0,z),(12.4,12.4,.8),trim,.12) for z in (12,26,40)]
for r_ in range(4):
    a=r_*pi/2; c,s=math.cos(a),math.sin(a); cyl(C,(5.4*s,-5.4*c,33),(5.85*s,-5.85*c,33),3.6,3.6,trim,CT,40); cyl(C,(5.8*s,-5.8*c,33),(6.02*s,-6.02*c,33),3.1,3.1,cream,CT,40)
    for h_,l_,w_ in ((2.4,2.4,.28),(.6,1.7,.36)): B((6.12*s+c*l_*.42*math.sin(h_),-6.12*c+s*l_*.42*math.sin(h_),33+l_*.42*math.cos(h_)),(w_,.12,l_),black,.02,(0,h_,a))
    for z in (8,18): B((5.5*s,-5.5*c,z),(2,.4,4.4),lit,.05,(0,0,a))
[B((a*4.4,b*4.4,46),(1.5,1.5,12),stone,.12) for a in(-1,1) for b in(-1,1)]; B((0,0,52.2),(12.4,12.4,1),trim,.12); cyl(C,(0,0,52.6),(0,0,70),8.4,.1,roofs[2],CT,4,.05).rotation_euler=(0,0,pi/4); ball(C,(0,0,70.3),.7,gold,par=CT); BELL=empty(C,(0,0,51),CT); q=[(0,0,-.6,.5),(0,0,-1,1.1),(0,0,-2.2,1.5),(0,0,-3.6,1.9),(0,0,-4.6,2.5),(0,0,-5,2.7)]; curve(C,[q],1,gold,BELL,res=10); ball(C,(0,0,-5.2),.6,iron,par=BELL); cyl(C,(-4.2,0,0),(4.2,0,0),.22,.22,wood,BELL,10)
# lighthouse on its own rock (Grandpa's place)
LX,LY=-175,150; o=npz(C,'isl1',rock); o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(rock); o.location=(LX,LY,3); o.scale=(2.2,2.2,1); LH=empty(C,(LX,LY,3))
for k in range(6): cyl(C,(0,0,k*7),(0,0,k*7+7),6-.45*k,6-.45*(k+1),white if k%2==0 else red,LH,36,.02)
cyl(C,(0,0,42),(0,0,43),5,5,iron,LH,30); cyl(C,(0,0,43),(0,0,48),2.6,2.6,lit,LH,20); cyl(C,(0,0,48),(0,0,52),4,.2,red,LH,24)
# mountains and clouds
for k in range(26):
    a=-2.0+4.0*k/25; rr=760+R.uniform(-60,120); o=npz(C,f'isl{1+k%2}',rock); o.location=(rr*math.cos(a),rr*math.sin(a),-12); o.rotation_euler=(pi,0,k); o.scale=(R.uniform(8,12),R.uniform(8,12),R.uniform(5,9))
CL=[]
for k in range(34):
    a=R.uniform(0,6.283); rr=R.uniform(480,900); o=npz(C,f'cl{k%3}',cloudm); o.data=bpy.data.meshes.get(f'cloud{k%3}') or o.data.copy(); o.data.name=f'cloud{k%3}'; o.data.materials.clear(); o.data.materials.append(cloudm); z=R.uniform(170,420); o.location=(rr*math.cos(a),rr*math.sin(a),z); s=R.uniform(26,60); o.scale=(s,s*1.2,s*.62); o.rotation_euler=(0,0,R.uniform(0,6)); CL.append(o)
exec(open(O+'/own.py').read()) if os.path.exists(O+'/own.py') and 0 else None
print('buildings',len(BO),'objects',len(bpy.data.objects),flush=True)
