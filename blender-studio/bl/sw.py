exec(open(__import__('os').environ['OUT']+'/set.py').read())
from mathutils.bvhtree import BVHTree
YC=(1,.6,.02); PC=(.34,.05,.95)
# ---------- sky, sun, sea light
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; bg=N['Background']; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sp.inputs[0]); rp=N.new('ShaderNodeValToRGB'); L.new(sp.outputs[2],rp.inputs[0]); e=rp.color_ramp.elements; e[0].position=0; e[0].color=(1,.62,.3,1); e[1].position=.75; e[1].color=(.06,.24,.78,1)
for p,c in ((.07,(1,.6,.36)),(.2,(.86,.56,.52)),(.4,(.26,.44,.84))): q=e.new(p); q.color=(*c,1)
L.new(rp.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.72
SUN=light(C,(-60,-20,30),(0,0,0),5,(1,.66,.34),.012,'SUN'); FIL=light(C,(40,-80,60),(0,0,0),.55,(.6,.6,1),.5,'SUN'); FIL.data.use_shadow=False
def disc_mat():
    m=bpy.data.materials.new('sund'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); t=N.new('ShaderNodeTexCoord'); g=N.new('ShaderNodeVectorMath'); g.operation='LENGTH'; L.new(t.outputs['Object'],g.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(g.outputs['Value'],r.inputs[0]); E=r.color_ramp.elements; E[0].position=.2; E[0].color=(1,1,1,1); E[1].position=1; E[1].color=(0,0,0,1)
    for p,v in ((.215,.5),(.4,.22),(.7,.06)): q=E.new(p); q.color=(v,v,v,1)
    em=N.new('ShaderNodeEmission'); em.inputs[0].default_value=(1,.72,.35,1); em.inputs[1].default_value=3; tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); L.new(r.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(em.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0]); m.surface_render_method='BLENDED'; return m
me=bpy.data.meshes.new('mo'); me.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)]); DISC=obj('sundisc',me,C,disc_mat()); DISC.visible_shadow=False
cd=bpy.data.cameras.new('c'); CAM=bpy.data.objects.new('c',cd); C.objects.link(CAM); sc.camera=CAM; cd.clip_end=4000; cd.clip_start=.3
def cam(p,to,lens=40,roll=0,f=0): CAM.location=p; q=(V(to)-V(p)).to_track_quat('-Z','Y'); CAM.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler(); cd.lens=lens; cd.dof.use_dof=f>0; cd.dof.aperture_fstop=f or 9; cd.dof.focus_distance=(V(to)-V(p)).length
# ---------- characters
def hair(p,v,m,col=C):
    h=p.h
    if v==0:
        box(col,(0,.08,1.2),(1.42,1.4,.45),m,.2,par=h); box(col,(0,.5,.8),(1.42,.6,1),m,.2,par=h)
        for i in range(20): a=R.uniform(0,6.28); r=R.uniform(.1,.6); cyl(col,(r*math.cos(a),r*math.sin(a),1.28),(r*math.cos(a)*1.7,r*math.sin(a)*1.7-.1,1.7+R.uniform(0,.3)),.24,.03,m,h,10)
    if v==1: box(col,(0,.06,1.22),(1.46,1.46,.46),m,.2,par=h,seg=5); box(col,(0,.42,.75),(1.46,.72,1.1),m,.25,par=h); [box(col,(-.5+.25*i,-.62,1.04),(.28,.2,.3),m,.08,(0,.2*(i%2*2-1),0),h) for i in range(5)]
    if v==2: ball(col,(0,.05,1.05),.86,m,(1,1,.72),h); ball(col,(0,.3,1.95),.42,m,par=h); [ball(col,(q*.8,.1,.72),.3,m,(.6,1,1.3),h) for q in (-1,1)]
    if v==3: [ball(col,(R.uniform(-.5,.5),R.uniform(-.3,.6),R.uniform(1.1,1.5)),R.uniform(.34,.48),m,par=h,seg=14) for _ in range(16)]
    if v==4: box(col,(0,0,1.32),(1.5,1.5,.5),m,.22,par=h,seg=5); box(col,(0,-.78,1.16),(1.4,.75,.12),m,.05,par=h)
def fix(p): [setattr(a.location,'x',k*1.53) for a,k in zip(p.arm,(-1,1))]
def person(v,sk,sh,pt,hr,faces,apron=False):
    p=Person(C,sk,sh,pt,faces); fix(p); hair(p,v,hr)
    if apron: box(C,(0,-.57,2.75),(1.5,.08,1.9),white,.03,par=p.root); box(C,(0,-.57,1.5),(1.7,.08,.7),white,.03,par=p.root)
    else: box(C,(0,-.55,3.86),(.6,.06,.2),white,.02,par=p.root); [ball(C,(0,-.55,z),.07,white,par=p.root,seg=8) for z in (2.4,2.9,3.4)]
    return p
PM={}; NP=8
for i in range(NP):
    p=person(i%5,SK[i%4],SH[i%6],PT[i%3],hairs[(i*2+1)%5],('happy','shock','blank','meh'),i==5)
    for ps in ('idle','up','wave'):
        for f in ('happy','shock','blank','meh'):
            if (ps=='up')!=(f=='blank') or (ps=='wave' and f!='happy'): continue
            p.face(f); p.arm[0].rotation_euler=(0,.05,0); p.arm[1].rotation_euler=(0,-.05,0) if ps=='idle' else (0,-2.6,0) if ps=='wave' else (-1.55,0,0)
            if ps=='up': p.arm[0].rotation_euler=(-1.55,0,0)
            PM[i,ps,f]=bakeroot(p.root,f'p{i}{ps}{f}')
    kill(p.root)
FOLK=[]
def folk(i,x,y,rot=0,ps='idle',f='happy',s=1): o=inst(PM[i%NP,ps,f],x,y,rot,s=s,n='folk'); o['k']=i%NP; FOLK.append(o); return o
def setf(o,ps,f): o.data=PM[o['k'],ps,f]
PIP=person(0,SK[0],yel,SH[0],hairs[0],('happy','proud','meh','oops')); PIP.root.scale=(.62,)*3; fix(PIP); box(C,(0,.78,3.05),(1.35,.45,1.5),red,.15,par=PIP.root)
class Vic:
    def __init__(s):
        r=s.root=empty(C); s.leg=[]; s.arm=[]
        for k in(-1,1):
            l=empty(C,(k*.72,0,9.6),r); box(C,(0,0,-4.5),(1.05,1.15,8.9),pdk,.1,par=l); box(C,(0,-.45,-9.2),(1.2,2.3,.78),black,.2,par=l); s.leg.append(l)
        box(C,(0,0,12.3),(2.7,1.5,5.3),pur,.14,par=r); box(C,(0,-.78,13.2),(.95,.1,3.4),white,.03,par=r); [box(C,(k*.62,-.84,13.3),(.42,.1,3.3),pdk,.04,(0,k*.12,0),r) for k in(-1,1)]; box(C,(0,-.88,14.55),(.7,.16,.36),red,.08,par=r); [ball(C,(0,-.86,z),.11,gold,par=r,seg=10) for z in(11.9,12.7,13.4)]; box(C,(0,0,9.62),(2.76,1.56,.42),black,.05,par=r); box(C,(0,-.8,9.62),(.5,.12,.5),gold,.04,par=r)
        for k in(-1,1):
            a=empty(C,(k*1.86,0,14.5),r); box(C,(0,0,-3),(.92,1.05,6.5),pur,.1,par=a); box(C,(0,0,-6.35),(1.02,1.15,.35),white,.05,par=a); box(C,(0,0,-7.1),(.9,1.0,1.1),white,.18,par=a); s.arm.append(a)
        s.h=empty(C,(0,0,15.1),r); cyl(C,(0,0,-.2),(0,0,.4),.42,.42,SK[0],s.h); box(C,(0,0,1.15),(1.7,1.6,1.75),SK[0],.34,par=s.h,seg=6)
        me=bpy.data.meshes.new('fp'); me.from_pydata([(-.8,0,-.8),(.8,0,-.8),(.8,0,.8),(-.8,0,.8)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); [setattr(uv.data[i],'uv',u) for i,u in enumerate(((0,0),(1,0),(1,1),(0,1)))]; f=obj('vf',me,C,facemat('smug'),(0,-.82,1.15),par=s.h); f.visible_shadow=False
        box(C,(0,.45,1.75),(1.86,.95,.7),hairs[1],.2,par=s.h); cyl(C,(0,0,2.06),(0,0,2.24),1.55,1.55,black,s.h,40); cyl(C,(0,0,2.2),(0,0,5.2),.92,1.06,black,s.h,40); cyl(C,(0,0,2.26),(0,0,2.8),.96,.98,pur,s.h,40)
        s.cape=empty(C,(0,.95,14.9),r); s.cm=None; s.set(1.6)
    def set(s,wd,t=0):
        me=bpy.data.meshes.new('cape'); nx,nz=22,14; P=[]
        for i in range(nx+1):
            for j in range(nz+1):
                u=i/nx*2-1; v=j/nz; hw=1.35+(wd-1.35)*v**.8 if wd<4 else 1.35+(wd-1.35)*min(1,v*2.2)**.7; z=-11.8*v+(0 if wd<4 else 2.2*abs(u)**1.5*(1-v*.4)); P.append((u*hw,.12+.95*v+.24*math.sin(u*8+t*3+v*2)*v,z))
        me.from_pydata(P,[],[(i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1) for i in range(nx) for j in range(nz)]); me.shade_smooth(); me.materials.append(pdk)
        if s.cm: old=s.cm.data; s.cm.data=me; bpy.data.meshes.remove(old)
        else: s.cm=obj('cape',me,C,par=s.cape); q=s.cm.modifiers.new('s','SOLIDIFY'); q.thickness=.12
VIC=Vic()
# ---------- truck, mailbox, duck
def truck():
    q=empty(C); B=lambda l,s,m,b=.08,r=(0,0,0):box(C,l,s,m,b,r,q); B((.9,0,3.5),(7.2,4.2,4.2),cream,.25); B((.9,0,1.75),(7.3,4.3,1.0),mint,.12); B((-3.9,0,2.7),(2.3,4.0,2.8),mint,.3); B((-4.3,0,3.4),(1.75,3.7,1.1),glass,.12); B((-5.1,0,1.45),(.35,4.1,.45),iron,.1); [ball(C,(-5.08,y,2.05),.33,lit,(.5,1,1),q) for y in(-1.4,1.4)]
    for x in(-3.5,2.9):
        for y in(-1.95,1.95): cyl(C,(x,y-.35,.95),(x,y+.35,.95),.95,.95,tire,q,28,.08); cyl(C,(x,y-.38,.95),(x,y+.38,.95),.45,.45,white,q,20)
    B((1.2,-2.12,4.0),(3.9,.1,1.7),glass,.04); B((1.2,-2.4,3.05),(4.2,.7,.16),wood,.04)
    for k in range(9): B((-.9+.525*k,-2.85,5.05),(.52,1.7,.1),pink if k%2 else white,.01,(.36,0,0))
    cyl(C,(1,0,5.6),(1,0,9.2),.35,1.45,cone,q,28); ball(C,(1,0,9.9),1.6,pink,(1,1,.9),q); ball(C,(1.1,0,11.5),1.25,white,(1,1,.92),q); ball(C,(1.1,0,12.85),.38,red,par=q); [cyl(C,(1+1.5*math.cos(a),1.5*math.sin(a),9.75),(1+1.5*math.cos(a),1.5*math.sin(a),8.7-.3*(k%3)),.3,.2,pink,q,10) for k,a in enumerate([j*.785 for j in range(8)])]; m=bakeroot(q,'truck'); kill(q); return m
def mailbox():
    q=empty(C); box(C,(0,0,1.0),(.32,.32,2.0),wood,.04,par=q); box(C,(0,0,2.3),(1.05,1.7,.75),SH[0],.05,par=q); cyl(C,(0,-.85,2.67),(0,.85,2.67),.52,.52,SH[0],q,28,.03); box(C,(0,-.88,2.42),(.75,.06,.75),white,.03,par=q); box(C,(.6,-.1,2.75),(.08,.12,.9),red,.02,par=q); box(C,(.6,-.36,3.05),(.08,.5,.34),red,.02,par=q); ball(C,(0,-.94,2.6),.07,gold,par=q,seg=8); m=bakeroot(q,'mailb'); kill(q); return m
dm=bpy.data.materials.new('duck'); dm.use_nodes=True; N=dm.node_tree.nodes; Lk=dm.node_tree.links; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.6; tcx=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); Lk.new(tcx.outputs['Object'],sx.inputs[0]); rr=N.new('ShaderNodeValToRGB'); rr.color_ramp.interpolation='CONSTANT'; rr.color_ramp.elements[0].color=(.92,.92,.9,1); rr.color_ramp.elements[1].position=.5; rr.color_ramp.elements[1].color=(1,.55,.01,1); mp=N.new('ShaderNodeMapRange'); mp.inputs[1].default_value=-1; Lk.new(sx.outputs[0],mp.inputs[0]); Lk.new(mp.outputs[0],rr.inputs[0]); Lk.new(rr.outputs[0],b.inputs['Base Color'])
def duck():
    q=empty(C); ball(C,(-.1,0,.82),.8,dm,(1.18,.82,.8),q,32); cyl(C,(-.75,0,.95),(-1.35,0,1.5),.4,.06,dm,q,16); cyl(C,(.42,0,1.1),(.52,0,1.75),.36,.33,dm,q,20); ball(C,(.55,0,2.0),.5,dm,par=q,seg=28); [ball(C,(-.15,k*.62,.9),.52,dm,(1.15,.28,.62),q,20) for k in(-1,1)]; box(C,(1.12,0,1.9),(.55,.5,.13),orange,.06,par=q); box(C,(1.08,0,1.77),(.45,.42,.09),orange,.04,par=q)
    for k in(-1,1): ball(C,(.72,k*.4,2.15),.13,white,par=q,seg=14); ball(C,(.77,k*.475,2.16),.075,black,par=q,seg=12); cyl(C,(0,k*.28,.05),(0,k*.28,.4),.07,.07,orange,q,8); box(C,(.14,k*.28,.05),(.55,.36,.08),orange,.03,par=q)
    m=bakeroot(q,'duckm'); kill(q); return m
TK=inst(truck(),34,-34,0,n='truck'); MB=inst(mailbox(),0,0,n='mailbox'); DK=inst(duck(),0,0,n='duck')
# ---------- market and people who live on the square (every spot is reserved)
STL=[]
for k in range(12):
    a=-1.75+k*.32; x,y=48*math.cos(a),48*math.sin(a)
    if free(x,y,2.9) and math.hypot(x-34,y+34)>13: take(x,y,2.9,'stall'); STL.append(inst(ST[k%4],x,y,a-pi/2,n='stall'))
BG=[]; k=0; rn=np.random.default_rng(8)
while len(BG)<46:
    a=rn.uniform(-2.1,2.1); rr=rn.uniform(27,52); x,y=rr*math.cos(a),rr*math.sin(a); k+=1
    if k>4000: break
    if free(x,y,2.3) and math.hypot(x-34,y+34)>14: take(x,y,2.3,'folk'); BG.append(folk(k,x,y,rn.uniform(0,6.28),'idle',('happy','meh')[k%2]))
# ---------- shadow ownership: one shared effect inside every material
G=bpy.data.node_groups.new('OWN','ShaderNodeTree'); G.interface.new_socket('Color',in_out='INPUT',socket_type='NodeSocketColor'); G.interface.new_socket('Color',in_out='OUTPUT',socket_type='NodeSocketColor'); G.interface.new_socket('Glow',in_out='OUTPUT',socket_type='NodeSocketColor'); N=G.nodes; L=G.links; gi_=N.new('NodeGroupInput'); go_=N.new('NodeGroupOutput'); geo=N.new('ShaderNodeNewGeometry')
def vec(): return N.new('ShaderNodeCombineXYZ')
def vm(op,a,b=None):
    q=N.new('ShaderNodeVectorMath'); q.operation=op; L.new(a,q.inputs[0]); b is not None and L.new(b,q.inputs[1]); return q.outputs['Value'] if op in('DOT_PRODUCT','LENGTH','DISTANCE') else q.outputs[0]
def mth(op,a,b=None,c=None,cl=False):
    q=N.new('ShaderNodeMath'); q.operation=op; q.use_clamp=cl
    for i,x in enumerate((a,b,c)):
        if x is None: continue
        if isinstance(x,(int,float)): q.inputs[i].default_value=x
        else: L.new(x,q.inputs[i])
    return q.outputs[0]
def val(v): q=N.new('ShaderNodeValue'); q.outputs[0].default_value=v; return q
CEN,RV,UV_,LV,WC=vec(),vec(),vec(),vec(),vec(); SZ,TM,ON,WR,WG_=val(10),val(1),val(0),val(-10),val(0); OC=N.new('ShaderNodeRGB'); WCOL=N.new('ShaderNodeRGB'); WCOL.outputs[0].default_value=(*PC,1)
sb=vm('SUBTRACT',geo.outputs['Position'],CEN.outputs[0]); t_=vm('DOT_PRODUCT',sb,LV.outputs[0]); U=mth('ADD',mth('DIVIDE',vm('DOT_PRODUCT',sb,RV.outputs[0]),SZ.outputs[0]),.5); V_=mth('ADD',mth('DIVIDE',vm('DOT_PRODUCT',sb,UV_.outputs[0]),SZ.outputs[0]),.5); cx=vec(); L.new(U,cx.inputs[0]); L.new(V_,cx.inputs[1]); IMG=bpy.data.images.new('mask',768,768,alpha=False,float_buffer=False); IMG.colorspace_settings.name='Non-Color'; im=N.new('ShaderNodeTexImage'); im.image=IMG; im.extension='CLIP'; L.new(cx.outputs[0],im.inputs[0]); srgb=N.new('ShaderNodeSeparateColor'); L.new(im.outputs[0],srgb.inputs[0])
fac=mth('MULTIPLY',vm('DOT_PRODUCT',geo.outputs['True Normal'],LV.outputs[0]),-14,cl=True); gate=mth('MULTIPLY',mth('MULTIPLY',mth('GREATER_THAN',t_,TM.outputs[0]),fac),ON.outputs[0]); m_=mth('MULTIPLY',srgb.outputs[0],gate); gl=mth('MULTIPLY',srgb.outputs[1],gate)
oi=N.new('ShaderNodeObjectInfo'); keep=mth('SUBTRACT',1,oi.outputs['Object Index'],cl=True); al=oi.outputs['Alpha']; ds=vm('DISTANCE',geo.outputs['Position'],WC.outputs[0]); wm=mth('MULTIPLY',mth('LESS_THAN',ds,WR.outputs[0]),keep); wg=mth('MULTIPLY',mth('MULTIPLY',mth('SUBTRACT',1,mth('DIVIDE',mth('ABSOLUTE',mth('SUBTRACT',ds,WR.outputs[0])),6),cl=True),WG_.outputs[0]),keep)
bwn=N.new('ShaderNodeRGBToBW'); L.new(gi_.outputs[0],bwn.inputs[0]); lum=mth('ADD',mth('MULTIPLY',bwn.outputs[0],1.25),.3)
def tint(col,own,f):
    a=N.new('ShaderNodeVectorMath'); a.operation='SCALE'; L.new(own,a.inputs[0]); L.new(lum,a.inputs['Scale']); q=N.new('ShaderNodeMix'); q.data_type='RGBA'; L.new(f,q.inputs[0]); L.new(col,q.inputs[6]); L.new(a.outputs[0],q.inputs[7]); return q.outputs[2]
c1=tint(gi_.outputs[0],OC.outputs[0],mth('MULTIPLY',m_,.88)); c2=tint(c1,WCOL.outputs[0],mth('MULTIPLY',wm,.74)); c3=tint(c2,oi.outputs['Color'],mth('MULTIPLY',al,.88)); L.new(c3,go_.inputs[0])
def sca(c,f): a=N.new('ShaderNodeVectorMath'); a.operation='SCALE'; L.new(c,a.inputs[0]); L.new(f,a.inputs['Scale']); return a.outputs[0]
L.new(vm('ADD',vm('ADD',sca(OC.outputs[0],mth('ADD',mth('MULTIPLY',gl,3.2),mth('MULTIPLY',m_,.24))),sca(WCOL.outputs[0],mth('ADD',mth('MULTIPLY',wg,3),mth('MULTIPLY',wm,.07)))),sca(oi.outputs['Color'],mth('MULTIPLY',al,.1))),go_.inputs[1])
for m in bpy.data.materials:
    if not m.use_nodes or 'Principled BSDF' not in m.node_tree.nodes or m.name in('sea','lit','cloud','duck') : continue
    n_=m.node_tree.nodes; l_=m.node_tree.links; b=n_['Principled BSDF']; q=n_.new('ShaderNodeGroup'); q.node_tree=G; s=b.inputs['Base Color']
    if s.is_linked: l_.new(s.links[0].from_socket,q.inputs[0])
    else: q.inputs[0].default_value=s.default_value
    l_.new(q.outputs[0],s); l_.new(q.outputs[1],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1
for o in bpy.data.objects: o.color=(1,1,1,0)
for o in allof(PIP.root): o.pass_index=1
NN=768
def fillhull(A,h):
    h=np.array(h); x0,y0=np.floor(h.min(0)).astype(int)-1; x1,y1=np.ceil(h.max(0)).astype(int)+2; x0,y0=max(0,x0),max(0,y0); x1,y1=min(NN,x1),min(NN,y1)
    if x1<=x0 or y1<=y0: return
    X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5); m=np.full(X.shape,9.); area=0
    n=np.roll(h,-1,0); area=(h[:,0]*n[:,1]-n[:,0]*h[:,1]).sum(); sg=1 if area>0 else -1
    for a,b in zip(h,n):
        d=b-a; l=math.hypot(*d)
        if l>1e-6: m=np.minimum(m,sg*(d[0]*(Y-a[1])-d[1]*(X-a[0]))/l)
    A[y0:y1,x0:x1]=np.maximum(A[y0:y1,x0:x1],np.clip(m+.5,0,1))
def blur(a,s):
    r=int(s*3); k=np.exp(-.5*(np.arange(-r,r+1)/s)**2); k/=k.sum(); f=np.fft.rfft(k,NN+2*r); 
    for _ in (0,1): p=np.pad(a,((0,0),(r,r))); a=np.fft.irfft(np.fft.rfft(p,axis=1)*np.fft.rfft(np.roll(np.pad(k,(0,p.shape[1]-len(k))),-r)),n=p.shape[1],axis=1)[:,r:-r].T
    return a.astype(np.float32)
def hull(p):
    p=p[np.lexsort((p[:,1],p[:,0]))]; 
    if len(p)<3: return p
    def half(q):
        h=[]
        for a in q:
            while len(h)>1 and (h[-1][0]-h[-2][0])*(a[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(a[0]-h[-2][0])<=0: h.pop()
            h.append(a)
        return h
    a=half(p); b=half(p[::-1]); return a[:-1]+b[:-1]
SD=V((1,0,-.2)).normalized()
def sun(az,el,e=5):
    global SD; az,el=math.radians(az),math.radians(el); SD=V((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),-math.sin(el))); SUN.rotation_euler=SD.to_track_quat('-Z','Y').to_euler(); SUN.data.energy=e
def sundisc(): p=CAM.location-SD*2600; DISC.location=p; DISC.scale=(620,)*3; DISC.rotation_euler=(SD).to_track_quat('Z','Y').to_euler()
def cast(root,size,col,tmin,strength=1,zc=None):
    """draw what the sun sees of this character, then every surface behind it gets that shape"""
    if root is None: ON.outputs[0].default_value=0; return
    bpy.context.view_layer.update(); rv=SD.cross(V((0,0,1))).normalized(); uv=rv.cross(SD).normalized(); c=root.matrix_world.translation+V((0,0,zc if zc else size*.45)); im=np.zeros((NN,NN),np.float32); M3=np.array([rv,uv])
    for o in allof(root):
        if o.type!='MESH' or o.hide_render or o.name.startswith('f_') or o.name.startswith('vf'): continue
        n=len(o.data.vertices); v=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',v); mw=np.array(o.matrix_world); w_=v.reshape(-1,3)@mw[:3,:3].T+mw[:3,3]-np.array(c); q=(w_@M3.T)/size+.5
        if o.name.startswith('cape'):
            Q=q*NN; [fillhull(im,hull(Q[list(f.vertices)])) for f in o.data.polygons]; continue
        h=hull(q*NN); len(h)>2 and fillhull(im,h)
    a=blur(im,1.1); g=blur(im,7); g2=blur(im,2.3); edge=np.clip(4*g2*(1-g2),0,1)**1.4+.35*np.clip(g*2,0,1)*(1-a); px=np.ones((NN,NN,4),np.float32); px[...,0]=a; px[...,1]=np.clip(edge,0,1); px[...,2]=0; IMG.pixels.foreach_set(px.ravel()); IMG.update()
    for n_,v in ((CEN,c),(RV,rv),(UV_,uv),(LV,SD)): [setattr(n_.inputs[i],'default_value',v[i]) for i in range(3)]
    SZ.outputs[0].default_value=size; TM.outputs[0].default_value=tmin; ON.outputs[0].default_value=strength; OC.outputs[0].default_value=(*col,1)
def wave(p,r,g=1): [setattr(WC.inputs[i],'default_value',p[i]) for i in range(3)]; WR.outputs[0].default_value=r; WG_.outputs[0].default_value=g
def ez(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def lerp(a,b,u): return a+(b-a)*u
def pop(t,d=.28): return 1 if t<0 or t>d else 1+.09*math.sin(pi*t/d)
def own(o,col,k=1): o.color=(*col,k)
ACT={}
PROP=[o for o in bpy.data.objects if o.name.startswith(('lamp','tree','stall'))]
def base():
    ACT.clear(); wave((0,0,0),-10,0); cast(None,1,YC,1); show(PIP.root,0); show(VIC.root,0)
    for o in (MB,DK): o.hide_render=True; o.pass_index=1
    for o in bpy.data.objects:
        if o.color[3]!=0: o.color=(1,1,1,0)
    for o in LN+[VEN]+PP: o.hide_render=True
    for o in bpy.data.objects:
        if o.name.startswith('bld'): o.scale=(1,1,1)
    for o in BG: o.hide_render=False
    TK.scale=(1,1,1); vs.exposure=.42; [setattr(o,'hide_render',False) for o in PROP]; BELL.rotation_euler=(0,0,0)
def pip(x,y,f='happy',rot=0): show(PIP.root,1); PIP.face(f); PIP.root.location=(x,y,0); PIP.root.rotation_euler=(0,0,rot); PIP.arm[0].rotation_euler=(0,.05,0); PIP.arm[1].rotation_euler=(0,-.05,0); [setattr(l,'rotation_euler',(0,0,0)) for l in PIP.leg]; PIP.h.rotation_euler=(0,0,0); ACT['pip']=PIP.root
def vic(x,y,rot=0,spread=0,t=0): show(VIC.root,1); VIC.root.location=(x,y,0); VIC.root.rotation_euler=(0,0,rot); VIC.set(1.5 if spread else 1.9,t); [setattr(a,'rotation_euler',(0,-k*(1.45 if spread else .1),0)) for a,k in zip(VIC.arm,(-1,1))]; VIC.h.rotation_euler=(0,0,0); ACT['victor']=VIC.root
def hidebg(x,y,r): [setattr(o,'hide_render',math.hypot(o.location.x-x,o.location.y-y)<r) for o in BG]
LN=[folk(i,-15+i*5.0,-20,0,'idle',('happy','meh','happy')[i%3]) for i in range(5)]; VEN=folk(5,28.6,-37.8,0,'idle','happy'); PP=[folk(i,-5.2+5.2*k,-26,0,'idle','happy') for k,i in enumerate((1,3,6))]
vs=sc.view_settings; sc.display_settings.display_device='sRGB'; vs.view_transform='Khronos PBR Neutral'
HB=sorted([b for b in BO if 74<math.hypot(b[1],b[2])<86],key=lambda b:abs(math.atan2(b[2],b[1])+.27))[:3]; HB=sorted(HB,key=lambda b:-math.atan2(b[2],b[1])); hm=HB[1]
def s1(t,u): base(); sun(15,11,5.5); vic(6,-1,-pi/2,1,t); cast(VIC.root,24,PC,4,ez(t*2+.45),11); k=ez(u); cam((lerp(-34,-32,k),lerp(-17,-46,k),lerp(20,74,k)),(lerp(24,56,k),lerp(4,8,k),lerp(11,-4,k)),25)
def s2(t,u): base(); sun(8.6,7.5,5.5); BELL.rotation_euler=(.15*0,.0,0); BELL.rotation_euler=(0,0,0); BELL.rotation_euler=(.62*math.sin(t*6.5+.8),0,0); cam((lerp(20,16,u),lerp(101,100.6,u),lerp(46,47,u)),(-14,96,48.5),33)
def s3(t,u):
    base(); sun(15,11,5.5); vic(6,-1,-pi/2,1,t); cast(VIC.root,24,PC,4,1,11)
    for o,x,y,_,_ in BO:
        dd=math.hypot(x-6,y+1); of=abs(math.atan2(y+1,x-6)-math.radians(15))*dd; d=t-.1-(dd-70)*.006
        if of<17 and 60<dd<150 and d>0: own(o,PC); s=pop(d); o.scale=(s,s,s)
    cam((lerp(18,28,u),lerp(-36,-30,u),lerp(84,72,u)),(lerp(66,76,u),17,3),28)
def s4(t,u):
    base(); sun(8,16); a=math.atan2(hm[2],hm[1])
    for k,b in enumerate(HB):
        d=t-.12-.17*k
        if d>0: own(b[0],PC); s=pop(d); b[0].scale=(s,s,s)
    r_=lerp(33,37,u); cam((r_*math.cos(a)-3*math.sin(a),r_*math.sin(a)-3,5.2),(80*math.cos(a),80*math.sin(a),8.6),23,.03); hidebg(r_*math.cos(a),r_*math.sin(a),7)
def s5(t,u):
    base(); sun(35,17); VEN.hide_render=False; d=t-.32; ACT.update(truck=TK,vendor=VEN)
    if d>0: own(TK,PC); s=pop(d); TK.scale=(s,s,s); setf(VEN,'idle','shock')
    else: setf(VEN,'wave','happy')
    cam((lerp(29,30.5,u),lerp(-62,-59.5,u),4.6),(33.2,-34,5.9),32,-.03); hidebg(32,-55,16)
def s6(t,u):
    base(); sun(30,17)
    for k,o in enumerate(PP):
        o.hide_render=False; ACT[f'p{k}']=o; d=t-.16-.14*k
        if d>0: own(o,PC); setf(o,'up','blank'); s=pop(d); o.scale=(s,s,s)
        else: setf(o,'idle',('happy','meh','happy')[k]); o.scale=(1,1,1)
    hidebg(0,-26,17); cam((lerp(-1.2,1.2,u),-41,4.4),(0,-26,3.7),36)
def s7(t,u):
    base(); sun(30,17); hidebg(0,-20,14)
    for k,o in enumerate(LN): o.hide_render=False; ACT[f'l{k}']=o; setf(o,'idle',('happy','meh','happy')[k%3])
    pip(9.6,-20,'happy' if u<.72 else 'oops'); PIP.arm[1].rotation_euler=(0,-2.5-.25*math.sin(t*13),0); k=ez(u*1.25); cam((lerp(-7,9.6,k),lerp(-36,-31.5,k),lerp(4.4,2.5,k)),(lerp(-7,8.9,k),-20,lerp(4.3,2.2,k)),36)
def mail(): MB.hide_render=False; MB.location=(4.0,-28.6,0); MB.rotation_euler=(0,0,-.25); own(MB,YC); ACT['mailbox']=MB
def s8(t,u): base(); sun(12,17); hidebg(2,-30,15); pip(-.6,-30,'proud'); PIP.arm[0].rotation_euler=(0,2.45,0); PIP.arm[1].rotation_euler=(0,-2.45,0); mail(); s=pop(t-.45); MB.scale=(s,s,s); cast(PIP.root,5.6,YC,1.6,1,2); cam((lerp(1.5,1.9,u),lerp(-43.5,-42.4,u),6.0),(1.7,-29.2,1.9),32)
def s9(t,u): base(); sun(12,17); hidebg(8,-30,14); DK.hide_render=False; DK.location=(8.2,-30,0); DK.rotation_euler=(0,.05*math.sin(t*9),-.12+.1*math.sin(t*4)); ACT['duck']=DK; cam((lerp(7.9,8.3,u),lerp(-37.2,-36.3,u),1.75),(8.3,-30,1.3),36)
def s10(t,u): base(); sun(40,17); hidebg(-4,-14,14); vic(-6,-14,.12,0,t); pip(-1.4,-16.5,'oops',-.4); PIP.h.rotation_euler=(-.35,0,-.35); VIC.h.rotation_euler=(.2,0,.2); VIC.arm[1].rotation_euler=(0,-.12,0); k=ez(u*1.3); cam((lerp(-3.4,-1.6,u),lerp(-27,-37.5,k),1.5),(-4.6,-14.5,lerp(4.5,9.9,k)),27)
def s11(t,u):
    base(); sun(8,13,5.2); vic(-6,-14,.12,1,t); mail(); pip(.4,-30,'meh'); hidebg(.4,-30,9); wave((-6,-14,0),max(0,t-.12)**1.35*235,1); k=ez(u*1.05); cam((lerp(-6,-34,k),lerp(-46,-84,k),lerp(8,44,k)),(lerp(1,26,k),lerp(-24,2,k),lerp(5,2,k)),27)
W=[x for s in json.load(open(O+'/shad_words.json'))['shots'] for x in s['words']]; TOT=json.load(open(O+'/shad_words.json'))['total']; import re; nm=lambda x:re.sub("[^a-z']",'',x.lower()); WL=[nm(x[2]) for x in W]
def at(q,o=-.04): q=q.split(); return W[next(i for i in range(len(W)) if WL[i:i+len(q)]==q)][0]+o
T=[(0,s1),(at('at sunset'),s2),(at('you own'),s3),(at('houses'),s4),(at('ice cream'),s5),(at('people'),s6),(at("im the" if "im" in WL else "i'm the"),s7),(at('i own a'),s8),(at('and half'),s9),(at('and this'),s10),(at('he owns'),s11),(TOT,None)]
EV=sc.eevee; EV.taa_render_samples=int(os.environ.get('SPP','12')); EV.use_raytracing=True; EV.ray_tracing_options.resolution_scale='4'
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=int(os.environ.get('PCT','100')); sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95; sc.render.use_persistent_data=True
def clear():
    c=CAM.location; a=cd.dof.focus_distance; f=CAM.matrix_basis.to_3x3()@V((0,0,-1))
    for o in PROP+BG:
        p=o.location+V((0,0,3 if o not in BG else 2.6)); d=(p-c).dot(f); w_=((p-c)-f*d).length
        if -3<d<min(a*1.02,46) and w_<max(3.5,.62*d+2): o.hide_render=True
def pose(t): i=max(k for k in range(len(T)-1) if T[k][0]<=t+1e-6); a,b=T[i][0],T[i+1][0]; T[i][1](t-a,(t-a)/(b-a)); sundisc(); clear(); return i+1
def go(t,out): pose(t); sc.render.filepath=out; bpy.ops.render.render(write_still=True)
def tree(objs):
    P,F=[],[]; dg=bpy.context.evaluated_depsgraph_get()
    for o in objs:
        if o.type not in('MESH','CURVE') or o.hide_render or o.name.startswith(('f_','vf')): continue
        e_=o.evaluated_get(dg); m=e_.to_mesh(); n=len(P); mw=o.matrix_world; P+=[mw@v.co for v in m.vertices]; F+=[[n+i for i in p.vertices] for p in m.polygons]; e_.to_mesh_clear()
    return (BVHTree.FromPolygons(P,F),P) if P else None
def check(t):
    """does anybody touch anybody or a building, float, or sit too close to the camera"""
    i=pose(t); bpy.context.view_layer.update(); bad=[]; A_={k:tree(allof(o)) for k,o in ACT.items()}
    near=[o for o in bpy.data.objects if o.name.startswith(('bld','lamp','tree','stall','folk','truck')) and not o.hide_render and o not in ACT.values()]
    for k,(b,P) in A_.items():
        lo=min(p.z for p in P); abs(lo)>.12 and bad.append(f'{k} feet at {lo:.2f}'); c=sum(P,V())/len(P); rad=max((p-c).length for p in P)
        for j,(b2,_) in A_.items():
            if j>k and b.overlap(b2): bad.append(f'{k} touches {j}')
        for o in near:
            if (o.location-c).to_2d().length<rad+7:
                q=tree([o]); 
                if q and b.overlap(q[0]): bad.append(f'{k} touches {o.name}')
        n=b.find_nearest(CAM.location); n[3]<1 and bad.append(f'camera {n[3]:.1f} from {k}')
    for o in near:
        if (o.location-CAM.location).length<16: q=tree([o]); d=q[0].find_nearest(CAM.location)[3]; d<1.2 and bad.append(f'camera {d:.1f} from {o.name}')
    return i,bad
import time; print('SHOTS',[round(a,2) for a,_ in T],flush=True)
if A[0]=='check':
    for i in range(len(T)-1):
        for f in (.02,.35,.65,.98): j,b=check(lerp(T[i][0],T[i+1][0],f)); print('CHECK shot',j,f,'OK' if not b else b,flush=True)
elif A[0]=='still':
    for x in A[1:]: n=int(float(x)); f=float(x)-n or .5; a,b=T[n-1][0],T[n][0]; t0=time.time(); go(a+(b-a)*f,f'{O}/st/{float(x):05.2f}.jpg'); print('STILL',x,round(time.time()-t0,1),flush=True)
else:
    os.makedirs(O+'/'+A[3],exist_ok=True)
    for f in range(int(A[1]),int(A[2])):
        p=f'{O}/{A[3]}/{f:04d}.jpg'
        if not os.path.exists(p): t0=time.time(); go(f/30,p); f%15 or print('F',f,round(time.time()-t0,1),flush=True)
