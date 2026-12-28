import sys,os,json; sys.path.insert(0,os.environ['OUT']); import lib; from lib import *
A=sys.argv[sys.argv.index('--')+1:]; sc=lib.start(); C=lib.STR; pi=math.pi; R=random.Random(9)
SK=[mat('sk0',(.9,.58,.42),.7,sss=.1),mat('sk1',(.36,.19,.11),.7,sss=.08),mat('sk2',(.8,.46,.3),.7,sss=.1),mat('sk3',(.62,.36,.21),.7,sss=.1)]
red=mat('red',(.72,.045,.035),.9,.35,14); blue=mat('blue',(.035,.17,.72),.9,.35,14); rdk=mat('rdk',(.28,.03,.03),.9,.3,14); bdk=mat('bdk',(.03,.06,.26),.9,.3,14); white=mat('white',(.9,.88,.82),.95,.5,16,var=.08); wood=mat('wood',(.42,.2,.09),.6,.35,2.2,(1,9,9),.35); woodv=mat('woodv',(.3,.14,.07),.6,.4,2.2,(9,9,1),.35); ropem=mat('rope',(.72,.5,.24),.95,.9,7,(1,1,1),.3); ropel=mat('ropel',(.8,.62,.35),.95,.4,20)
stR=mat('stR',(.78,.56,.42),.95,.5,3); stB=mat('stB',(.6,.68,.74),.95,.5,3); rfR=mat('rfR',(.62,.07,.04),.8,.8,3,(1,6,1),.3); rfB=mat('rfB',(.04,.2,.62),.8,.8,3,(1,6,1),.3); lit=mat('lit',(1,.62,.22),emit=1.4)
grass=mat('grass',(.16,.42,.05),.95,.8,3,var=.25); blade=mat('blade',(.24,.55,.06),.8,.01,2,var=.4); dirt=mat('dirt',(.33,.17,.08),.95,1,3,var=.3); rock=mat('rock',(.46,.38,.35),.9,1,.9,(1,1,.5),.4); cloudm=mat('cloud',(.95,.95,1),1,sss=.3); lfR=mat('lfR',(.8,.16,.03),.9,1,6,var=.45); lfB=mat('lfB',(.03,.42,.5),.9,1,6,var=.45); gold=mat('gold',(.9,.55,.12),.3,metal=.9); hairs=[mat('h0',(.9,.6,.12),.6,.4,9,(4,4,1)),mat('h1',(.03,.022,.03),.55,.3,8),mat('h2',(.35,.13,.04),.7,.4,9,(4,4,1)),mat('h3',(.75,.25,.04),.7,.4,9,(4,4,1))]
def smooth(q,k=7):
    P=[np.array(x,float) for x in q]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for j in range(k): t=j/k; o.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o+[tuple(P[-2])]
# ---------- sky: horizon / mid / top colours are changed per shot
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; bg=N['Background']; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sp.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; L.new(sp.outputs[2],mr.inputs[0]); rp=N.new('ShaderNodeValToRGB'); L.new(mr.outputs[0],rp.inputs[0]); RP=rp.color_ramp; RP.elements[0].position=.36; RP.elements[1].position=.8; e=RP.elements.new(.5); e=RP.elements.new(.6)
vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=70; L.new(tc.outputs['Generated'],vo.inputs[0]); lt=N.new('ShaderNodeMapRange'); lt.inputs[1].default_value=.03; lt.inputs[2].default_value=.08; lt.inputs[3].default_value=0; lt.inputs[4].default_value=0; L.new(vo.outputs['Distance'],lt.inputs[0]); ad=N.new('ShaderNodeMix'); ad.data_type='RGBA'; ad.blend_type='ADD'; ad.inputs[0].default_value=1; L.new(rp.outputs[0],ad.inputs[6]); L.new(lt.outputs[0],ad.inputs[7]); L.new(ad.outputs[2],bg.inputs[0])
SUN=light(C,(-20,-30,40),(0,0,0),3,(1,.9,.75),.03,'SUN'); RIM=light(C,(20,40,20),(0,0,0),1,(.6,.75,1),.1,'SUN')
def aim(o,p): o.rotation_euler=(-V(p)).to_track_quat('-Z','Y').to_euler()
def sky(k):
    lo,ho,mi,to,st,se,scol,sp_,re,rcol,star,cc,ex={'noon':((.55,.8,1),(.62,.86,1),(.2,.56,1),(.03,.22,.8),.62,3.6,(1,.92,.78),(-16,-22,30),1.0,(.7,.85,1),0,(.95,.95,1),.0),
     'storm':((.12,.03,.06),(1,.36,.1),(.34,.05,.1),(.05,.012,.06),.75,3.0,(1,.74,.6),(-14,-24,20),2.6,(1,.3,.15),0,(.3,.16,.2),.45),
     'sunset':((.7,.25,.3),(1,.55,.2),(.95,.3,.28),(.16,.1,.5),.75,3.6,(1,.66,.36),(-20,-18,14),1.8,(1,.45,.5),0,(1,.66,.55),.1),
     'night':((.04,.1,.4),(.07,.2,.7),(.03,.09,.42),(.008,.02,.16),.95,1.3,(.5,.65,1),(18,-14,30),1.8,(.4,.6,1),1.6,(.3,.4,.75),.8),
     'morning':((.8,.85,.95),(1,.9,.72),(.45,.8,.95),(.12,.45,.85),.62,3.4,(1,.88,.7),(-20,-24,24),1.2,(1,.85,.7),0,(1,.95,.93),.0)}[k]
    for e,c in zip(sorted(RP.elements,key=lambda e:e.position),(lo,ho,mi,to)): e.color=(*c,1)
    bg.inputs[1].default_value=st; SUN.data.energy=se; SUN.data.color=scol; aim(SUN,sp_); RIM.data.energy=re; RIM.data.color=rcol; aim(RIM,(12,34,16)); lt.inputs[3].default_value=star; cloudm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*cc,1); vs.exposure=ex; MOON.hide_render=k!='night'
exec(open(os.environ['OUT']+'/gi.py').read().split("def halo():")[1].join(['def halo():','']).split("me=bpy.data.meshes.new('mo')")[0])
me=bpy.data.meshes.new('mo'); me.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)]); MOON=obj('moon',me,C,halo()); MOON.visible_shadow=False
cd=bpy.data.cameras.new('c'); CAM=bpy.data.objects.new('c',cd); C.objects.link(CAM); sc.camera=CAM; cd.clip_end=900
def cam(p,to,lens=40,roll=0,f=0): CAM.location=p; q=(V(to)-V(p)).to_track_quat('-Z','Y'); CAM.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler(); cd.lens=lens; cd.dof.use_dof=f>0; cd.dof.aperture_fstop=f or 9; cd.dof.focus_distance=(V(to)-V(p)).length
def moon(p,s): MOON.location=p; MOON.scale=(s,)*3; MOON.rotation_euler=(CAM.location-V(p)).to_track_quat('Z','Y').to_euler()
# ---------- islands
ISL=[]; CX=17.2
for k,sd in ((-1,1),(1,2)):
    I=empty(C,(k*CX,0,0)); ISL.append(I); o=npz(C,f'isl{sd}',grass,par=I); me=o.data
    if len(me.materials)<3: me.materials.append(dirt); me.materials.append(rock)
    z=np.zeros(len(me.polygons)*3,np.float32); me.polygons.foreach_get('center',z); z=z.reshape(-1,3); mi=np.where(z[:,2]>-.55+.25*np.sin(z[:,0]*2.3)*np.sin(z[:,1]*2.1),0,np.where(z[:,2]>-1.7+.4*np.sin(z[:,0]*1.7+1)*np.sin(z[:,1]*1.9),1,2)).astype(np.int32); me.polygons.foreach_set('material_index',mi)
    rn=np.random.default_rng(sd); n=26000; a=rn.uniform(0,6.283,n); r=np.sqrt(rn.uniform(0,1,n))*.95; x,y=13*r*np.cos(a),10*r*np.sin(a); h=rn.uniform(.18,.55,n); t=rn.uniform(0,6.283,n); b=.055; lx,ly=rn.normal(0,.13,n),rn.normal(0,.13,n); zz=-.05*np.sin(x*.7)*np.sin(y*.8)-.06
    v=np.stack([np.stack([x-b*np.cos(t),y-b*np.sin(t),zz],1),np.stack([x+b*np.cos(t),y+b*np.sin(t),zz],1),np.stack([x+lx,y+ly,zz+h],1)],1).reshape(-1,3); g=bpy.data.meshes.new('gr'); g.from_pydata(v.tolist(),[],np.arange(n*3).reshape(-1,3).tolist()); obj('gr',g,C,blade,par=I)
    fm=[mat('f0',(1,.85,.2),.8),mat('f1',(.95,.95,.95),.8),mat('f2',(1,.35,.45),.8) if k<0 else mat('f3',(.5,.55,1),.8)]
    for i in range(110): a=R.uniform(0,6.283); r=math.sqrt(R.random())*.93; ball(C,(13*r*math.cos(a),10*r*math.sin(a),R.uniform(.3,.55)),.12,fm[i%3],(1,1,.6),I,8)
    ph,rf,st=(rfR,rfR,stR) if k<0 else (rfB,rfB,stB)
    def house(x,y,wd,h,rot):
        q=empty(C,(x,y,0),I); q.rotation_euler=(0,0,rot); d=wd*.85; box(C,(0,0,h/2),(wd,d,h),st,.06,par=q); rh=wd*.6; a,b=wd/2+.55,d/2+.5; m=bpy.data.meshes.new('rf'); m.from_pydata([(-a,-b,h-.3),(a,-b,h-.3),(0,-b,h+rh),(-a,b,h-.3),(a,b,h-.3),(0,b,h+rh)],[],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)]); o=obj('rf',m,C,rf,par=q); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.28
        g=bpy.data.meshes.new('g'); a-=.7; g.from_pydata([(-a,-b-.12,h-.2),(a,-b-.12,h-.2),(0,-b-.12,h+rh-.7)],[],[(0,1,2)]); obj('g',g,C,st,par=q)
        for i in (-1,1): box(C,(i*wd/2*.97,-d/2-.08,h/2),(.3,.3,h),woodv,.04,par=q)
        for z in (.2,h*.52,h-.1): box(C,(0,-d/2-.08,z),(wd+.1,.28,.3),woodv,.04,par=q)
        box(C,(0,-d/2-.1,h*.2),(1.5,.25,h*.4),wood,.05,par=q); ball(C,(.5,-d/2-.28,h*.2),.1,gold,par=q,seg=10)
        for x_,z in ((-.31,.27),(.31,.27),(-.28,.77),(.28,.77)):
            box(C,(x_*wd,-d/2-.08,h*z),(1.05,.2,1.2),lit,.02,par=q); box(C,(x_*wd,-d/2-.2,h*z),(.09,.1,1.2),woodv,.02,par=q); box(C,(x_*wd,-d/2-.2,h*z),(1.05,.1,.09),woodv,.02,par=q); box(C,(x_*wd,-d/2-.25,h*z-.68),(1.3,.35,.16),woodv,.03,par=q)
        cyl(C,(wd*.27,.6,h),(wd*.27,.6,h+rh*1.0),.42,.4,mat('br',(.4,.17,.11),.9,.8,3),q,10)
    house(k*-6.2,6.1,5.2,5.2,k*.1); house(k*2.2,6.6,5.6,6.6,-k*.06); house(k*8.6,4.6,4.6,5,-k*.5)
    lf=lfR if k<0 else lfB
    for x,y,s in ((k*-9.3,5.4,1.0),(k*-2.1,7.8,1.35),(k*6.1,7.4,1.3),(k*10.6,-1.2,.9),(k*4,-7.6,.6)):
        cyl(C,(x,y,-.2),(x+.2,y,3.6*s),.38*s,.24*s,woodv,I,10)
        for j in range(4): o=npz(C,f'cl{j%3}',cloudm,par=I); o.data=lib.bpy.data.meshes.get(f'lf{k}{j%3}') or o.data.copy(); o.data.name=f'lf{k}{j%3}'; o.data.materials.clear(); o.data.materials.append(lf); o.location=(x+R.uniform(-.7,.7)*s,y+R.uniform(-.5,.5)*s,(3.7+j*.75)*s); o.scale=(s*(.95-.13*j),s*(1.5-.2*j),s*(1.15-.1*j)); o.rotation_euler=(0,0,R.uniform(0,6))
    for x in (k*-10.9,): # team flag at the cliff edge
        cyl(C,(x,3.4,-.3),(x,3.4,9.9),.13,.1,woodv,I); ball(C,(x,3.4,10),.25,gold,par=I); m=bpy.data.meshes.new('fl'); nx,nz=16,8; m.from_pydata([(x+k*3*i/nx,3.4+.3*math.sin(i*.75+j*.2),9.6-1.9*j/nz-.12*math.sin(i*.6)) for i in range(nx+1) for j in range(nz+1)],[],[(i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1) for i in range(nx) for j in range(nz)]); m.shade_smooth(); obj('fl',m,C,red if k<0 else blue,par=I)
    cyl(C,(k*7.4,0,-.5),(k*7.4,0,4.6),.8,.72,woodv,I); ball(C,(k*7.4,0,4.7),.8,wood,(1,1,.5),I); curve(C,[[(k*7.4+.98*math.cos(a/6),.98*math.sin(a/6),2.55+a/6*.095) for a in range(66)]],.33,ropem,I)
# ---------- rope: three twisted strands
def ropemesh(path,par=None,r=.34,tw=2.3):
    P=[V(p) for p in smooth(path,14)]; S=[[],[],[]]; s=0; prev=P[0]
    for i,p in enumerate(P):
        s+=(p-prev).length; prev=p; d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); u=V((0,1,0)); u=(u-d*u.dot(d)).normalized(); v=d.cross(u)
        for j in range(3): a=s*tw+j*2.094; S[j].append(tuple(p+u*r*.56*math.cos(a)+v*r*.56*math.sin(a)))
    o=curve(C,S,r*.6,ropem,par,res=5); return o
RZ=3.12; sag=lambda x:RZ-.75*math.exp(-(x/5)**2)
ROPE=ropemesh([(x*.5,0,sag(x*.5)) for x in range(-48,49)])
RH=[ropemesh([(k*-7,-.2,2.9),(k*-3,-.1,3.05),(k*2,0,RZ),(k*8,0,RZ),(k*11.4,0,RZ-.1),(k*12.8,0,RZ-1.2),(k*13.3,.1,-1.5),(k*13.2,.2,-5),(k*13.6,.1,-8)],I) for k,I in ((1,ISL[0]),(-1,ISL[1]))]
FR=curve(C,[[(R.uniform(-22,22),0,0)]*2],.01,ropel)  # placeholder
fr=[]
for i in range(700):
    x=R.uniform(-22,22); a=R.uniform(0,6.28); r=.36; z=sag(x); fr.append([(x,r*math.cos(a),z+r*math.sin(a),1),(x+R.uniform(-.12,.12),(r+.09)*math.cos(a),z+(r+.09)*math.sin(a),.7),(x+R.uniform(-.25,.25),(r+.2)*math.cos(a+.2),z+(r+.18)*math.sin(a+.2),.3)])
FZ=curve(C,fr,.011,ropel,res=1)
# ---------- people
HOLD=-1.18
def hair(p,v,m,band=None):
    h=p.h
    if v==0:
        box(C,(0,.08,1.2),(1.42,1.4,.45),m,.2,par=h); box(C,(0,.5,.8),(1.42,.6,1),m,.2,par=h)
        for i in range(18): a=R.uniform(0,6.28); r=R.uniform(.1,.6); cyl(C,(r*math.cos(a),r*math.sin(a),1.28),(r*math.cos(a)*1.7,r*math.sin(a)*1.7-.1,1.72+R.uniform(0,.25)),.24,.03,m,h,10)
    if v==1: box(C,(0,.06,1.22),(1.46,1.46,.46),m,.2,par=h,seg=5); box(C,(0,.42,.75),(1.46,.72,1.1),m,.25,par=h); [box(C,(-.5+.25*i,-.62,1.02),(.28,.2,.34),m,.08,(0,.2*(i%2*2-1),0),h) for i in range(5)]
    if v==2: ball(C,(0,.05,1.05),.86,m,(1,1,.72),h); ball(C,(0,.3,1.95),.42,m,par=h); [ball(C,(q*.78,.1,.72),.3,m,(.6,1,1.3),h) for q in (-1,1)]
    if v==3: [ball(C,(R.uniform(-.5,.5),R.uniform(-.3,.6),R.uniform(1.05,1.5)),R.uniform(.34,.5),m,par=h,seg=14) for _ in range(16)]
    if band: box(C,(0,0,1.0),(1.36,1.36,.24),band,.08,par=h); [box(C,(.35+.1*i,.8,.85-.2*i),(.2,.35,.55),band,.06,(.5,.3*i,.4),h) for i in range(2)]
def mk(team,v,faces,band=None,sk=None,hm=None):
    p=Person(C,SK[(v+ (team>0))%4 if sk is None else sk],red if team<0 else blue,rdk if team<0 else bdk,faces); hair(p,v,hairs[(v+1)%4 if hm is None else hm],band); [setattr(a,'rotation_euler',(HOLD,0,0)) for a in p.arm]; c=white; box(C,(0,-.55,3.0),(.5,.04,.5),white,.02,(0,pi/4,0),p.root); return p
def bake(p,name):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); new=[]
    for o in allof(p.root):
        if o.type in('MESH','CURVE') and not o.hide_render: m=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg); (m.uv_layers[0] if m.uv_layers else m.uv_layers.new()).name='UVMap'; q=bpy.data.objects.new('t',m); q.matrix_world=o.matrix_world.copy(); C.objects.link(q); new.append(q)
    with bpy.context.temp_override(active_object=new[0],selected_editable_objects=new,selected_objects=new,object=new[0]): bpy.ops.object.join()
    o=new[0]; m=o.data; m.transform(o.matrix_world); m.name=name; bpy.data.objects.remove(o); return m
EX={'strain':0,'glareL':.75,'glareR':-.75,'scream':0,'sleep':0,'happy':0,'shock':.0}; BK={}
for tm in (-1,1):
    for v in range(4):
        p=mk(tm,v,('strain','glare','scream','sleep','shock'))
        for ex in ('strain','glareL','glareR','scream','sleep','shockL','shockR'):
            if (ex[:5]=='glare' and tm<0) or (ex[:5]=='shock' and tm>0): continue
            p.face(ex.rstrip('LR')); p.h.rotation_euler=(.18 if ex=='sleep' else 0,.22 if ex=='sleep' else 0,.75 if ex[-1]=='L' else -.75 if ex[-1]=='R' else 0); a=HOLD if ex!='scream' else -3.35; [setattr(q,'rotation_euler',(a,0,s*.12)) for q,s in zip(p.arm,(-1,1))]; BK[tm,v,ex]=bake(p,f'{tm}{v}{ex}')
        for o in allof(p.root)[::-1]: bpy.data.objects.remove(o)
CR=[]
for tm,I in ((-1,ISL[0]),(1,ISL[1])):
    for row,n in ((0,7),(1,6)):
        for i in range(n):
            x=tm*(6.7+2.35*i+(1.2 if row else 0)); o=bpy.data.objects.new('cr',BK[tm,(i*3+row+1)%4,'strain']); C.objects.link(o); o.parent=I; o.location=(x-tm*CX,1.62 if row==0 else -1.62,0); s=(1,.9,1.06,.95)[(i+row)%4]; o.scale=(1,1,s) if 0 else (1,1,1); CR.append((o,tm,row,i,(i*3+row+1)%4))
def crowd(ex='strain',front=False,t=0,skip=()):
    for o,tm,row,i,v in CR:
        e_=ex(tm,row,i) if callable(ex) else ex; o.data=BK[tm,v,e_]; o.hide_render=(row==1 and not front) or (tm,row,i) in skip
        pull=.05*math.sin(t*9+i*.5+row); o.rotation_euler=(0,(tm*(.16+pull))*(1 if row==0 else -1) if e_ not in('sleep','scream') else (tm*.05 if e_=='sleep' else .1*math.sin(t*21+i*2)),0 if row==0 else pi)
        if e_=='scream': o.location.z=.25*abs(math.sin(t*14+i*1.3))
        else: o.location.z=0
H=mk(-1,0,('strain','chomp','munch','sleep','itch','oops','happy','shock'),band=white,sk=0,hm=0); HX=-6.7
B=mk(1,3,('strain','oops'),sk=2,hm=3); BX=6.7+2.35
def hero(f,on=True,lean=-.12): show(H.root,on); H.face(f); H.F[f].hide_render=not on; [setattr(o,'hide_render',True) for k,o in H.F.items() if k!=f or not on]; H.root.location=(HX,1.62,0); H.root.rotation_euler=(0,lean,0); H.h.rotation_euler=(0,0,0); [setattr(a,'rotation_euler',(HOLD,0,0)) for a in H.arm]
def bguy(on,f='oops'):
    show(B.root,on)
    if on: B.face(f)
    B.root.location=(BX,1.62,0); B.root.rotation_euler=(0,.05,0)
# donut on a string, butterfly, snot bubble
DN=empty(C); import bmesh
def torus(R_,r,col,m,z0=-9,par=None):
    n,k=36,16; vs=[((R_+r*math.cos(b))*math.cos(a),r*math.sin(b),(R_+r*math.cos(b))*math.sin(a)) for a in [6.2832*i/n for i in range(n)] for b in [6.2832*j/k for j in range(k)]]; me=bpy.data.meshes.new('to'); me.from_pydata(vs,[],[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)]); me.shade_smooth(); return obj('to',me,col,m,par=par)
torus(.42,.25,C,mat('dough',(.75,.42,.15),.7,.3,8),par=DN); q=torus(.42,.262,C,mat('ice',(1,.25,.5),.25),par=DN); q.location=(0,-.05,0); q.scale=(.97,.95,.97)
for i in range(34): a=R.uniform(0,6.28); r=.42+R.uniform(-.13,.13); box(C,(r*math.cos(a),-.3+abs(r-.42)*.5,r*math.sin(a)),(.12,.035,.035),mat(f'sp{i%4}',[(1,.9,.2),(.2,.7,1),(1,1,1),(.3,.9,.3)][i%4],.5),.012,(0,R.uniform(0,3),0),DN,seg=2)
curve(C,[[(0,0,.6),(0,0,9)]],.035,ropel,DN)
BF=empty(C); wm=mat('wing',(1,.5,.04),.6,.2,9); wk=mat('wingk',(.03,.02,.03),.6); ball(C,(0,0,0),.07,wk,(.8,.8,3),BF,10); WG=[]
for s in (-1,1):
    e_=empty(C,(0,0,0),BF); WG.append(e_)
    for (cx,cz,rx,rz) in ((.32,.2,.33,.3),(.25,-.2,.24,.2)):
        for m,k_,y in ((wk,1.13,.0),(wm,.9,-.012)): me=bpy.data.meshes.new('wg'); me.from_pydata([(s*(cx+rx*k_*math.cos(a*.2618)),y,cz+rz*k_*math.sin(a*.2618)) for a in range(24)],[],[tuple(range(24))]); obj('wg',me,C,m,par=e_)
curve(C,[[(0,0,.2),(s*.08,-.03,.38),(s*.16,-.05,.45)] for s in(-1,1)],.012,wk,BF)
bm=bpy.data.materials.new('bub'); bm.use_nodes=True; b_=bm.node_tree.nodes['Principled BSDF']; b_.inputs['Base Color'].default_value=(.6,.9,1,1); b_.inputs['Alpha'].default_value=.38; b_.inputs['Roughness'].default_value=.05; bm.surface_render_method='BLENDED'; SN=ball(C,(0,0,0),1,bm,seg=32); SN.visible_shadow=False
# ---------- clouds and far islands
CL=[]
def cl(p,s,sy=1): o=npz(C,f'cl{len(CL)%3}',cloudm); o.location=p; o.scale=(s,s*sy,s); o.rotation_euler=(0,0,R.uniform(-.5,.5)); CL.append((o,p))
for x,y,z,s in ((-30,75,24,8),(34,85,34,9),(4,110,52,11),(-46,120,58,12),(48,130,8,12),(-14,95,6,8),(-60,110,-4,13),(16,70,-6,7),(-24,60,-16,8),(30,60,-22,9),(-4,140,30,13)): cl((x,y,z),s)
for i in range(46): cl((R.uniform(-75,75),R.uniform(-12,150),R.uniform(-46,-36)),R.uniform(8,15),1.4)
for x,y,z,s,sd in ((-34,90,2,.55,2),(38,110,14,.7,1),(6,150,-6,.8,2),(-60,150,28,.8,1),(22,75,26,.28,1)):
    e_=empty(C,(x,y,z)); e_.scale=(s,)*3; o=npz(C,f'isl{sd}',grass,par=e_)
    for j in range(5): q=npz(C,f'cl{j%3}',cloudm,par=e_); q.data=bpy.data.meshes[f'lf{(-1)**j}{j%3}']; q.location=(R.uniform(-7,7),R.uniform(-5,5),2.2); q.scale=(1.6,1.6,1.7)
DB=[box(C,(0,0,0),(R.uniform(.3,1.3),R.uniform(.3,1.2),R.uniform(.3,1.1)),rock if i%3 else dirt,.12,(R.uniform(0,3),R.uniform(0,3),0)) for i in range(26)]; DP=[(R.uniform(-22,22),R.uniform(-9,4),R.uniform(-14,2),R.uniform(.6,1.4)) for _ in DB]
vs=sc.view_settings; sc.display_settings.display_device='sRGB'; vs.view_transform='Khronos PBR Neutral'
def ez(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def lerp(a,b,u): return a+(b-a)*u
def base(k,t):
    sky(k); [setattr(o,'location',(p[0]+t*.5,p[1],p[2])) for o,p in CL]; ISL[0].location=(-CX,0,0); ISL[1].location=(CX,0,0); [setattr(i,'rotation_euler',(0,0,0)) for i in ISL]; [setattr(o,'hide_render',True) for o in RH+DB]; ROPE.hide_render=FZ.hide_render=False; show(DN,0); show(BF,0); SN.hide_render=True; bguy(False); hero('strain'); ROPE.location=FZ.location=(0,0,.02*math.sin(t*40))
HS=((-1,0,0),); BS=((1,0,1),)
def s1(t,u): base('noon',t); crowd('strain',False,t,HS); hero('strain'); k=ez(u); cam((lerp(-3,-6,k),lerp(-36,-54,k),lerp(6,11,k)),(0,0,lerp(1.2,-.5,k)),34)
def s2(t,u): base('noon',t); crowd('strain',False,t,HS); hero('strain',lean=-.16+.05*math.sin(t*9)); cam((lerp(-7.4,-9.2,u),-7.6,4.3),(lerp(-7.9,-9.3,u),1.6,4.3),36,.03)
def s3(t,u): base('noon',t); crowd('strain',False,t,HS); cam((lerp(7.6,9.4,u),-7.6,4.3),(lerp(8.1,9.5,u),1.6,4.3),36,-.03)
def s4(t,u): base('noon',t); crowd('strain',False,t,HS); hero('strain',lean=-.16+.05*math.sin(t*9)); cam((lerp(2.6,-1.6,ez(u)),-4.6,lerp(4.6,4.2,u)),(-6.6,.7,3.75),30,.05)
def s5(t,u):
    base('noon',t); crowd(lambda tm,r,i:'strain' if tm<0 or t<.35 else 'glareR' if i>1 else 'glareL',False,t if t<.35 else 0,HS+BS); bguy(True,'strain' if t<.3 else 'oops'); k=ez((t-.05)*4); B.arm[0].rotation_euler=(lerp(HOLD,-2.95,k),0,-.12+.12*math.sin(t*16)*k); B.arm[1].rotation_euler=(HOLD,0,0); B.h.rotation_euler=(0,0,.25*math.sin(t*5)*k); cam((BX-.3,lerp(-9.3,-7.6,u),4.6),(BX,1.6,4.35),36)
def s6(t,u):
    base('storm',t); crowd('scream',False,t,HS); hero('shock',False); show(H.root,0); [setattr(o,'hide_render',True) for o in H.F.values()]; ROPE.hide_render=FZ.hide_render=True; [setattr(o,'hide_render',False) for o in RH+DB]; d=26*max(0,t-.12)**2
    for I,k in zip(ISL,(-1,1)): I.location=(k*(CX+1.6*ez(u)),0,-d*(1 if k<0 else .82)); I.rotation_euler=(.05*u,k*-.34*ez(u*1.1),0)
    for o,(x,y,z,v_) in zip(DB,DP): o.location=(x,y,z-d*v_*.7+2); o.rotation_euler=(t*4*v_,t*3*v_,0)
    sh=.35*math.sin(t*61); cam((-4+sh,-43,13+.3*math.sin(t*53)),(0,0,-1-d*.72),37,.07*math.sin(t*9))
def s7(t,u):
    base('sunset',t); crowd('strain',False,t,HS); b=(t*2.6)%1; hero('chomp' if b<.42 else 'munch'); show(DN,1); H.h.rotation_euler=(-.1*math.sin(b*6.28),0,.3); DN.scale=(.85,)*3; DN.location=(HX+.92-.22*max(0,math.sin(b*6.28)),.25,4.5); DN.rotation_euler=(0,.25*math.sin(t*3.2),.2*math.sin(t*4)); cam((HX+.9,lerp(-7.0,-6.0,u),4.7),(HX-.1,1.4,4.35),36,-.03,4)
def s8(t,u):
    base('night',t); crowd('sleep',False,0,HS); hero('sleep',lean=-.05); H.h.rotation_euler=(.1,.2+.03*math.sin(t*3),.1); s=.12+.34*(.5-.5*math.cos(t*3.4)); SN.hide_render=False; H.root.rotation_euler=(.02*math.sin(t*3),-.05,0); SN.location=(HX+.1+s*.8,.75-s*.55,4.42+s*.2); SN.scale=(s,)*3; cam((HX+1.5,lerp(-7.9,-7.2,u),4.2),(HX+.15,1.5,4.75),36,.03,4); moon((14,150,58),24)
def fly(t,p): show(BF,1); BF.location=p; BF.rotation_euler=(.2,0,.1*math.sin(t*3)); [setattr(g,'rotation_euler',(0,0,s*(.55+.6*math.sin(t*26)))) for g,s in zip(WG,(1,-1))]
def s9(t,u):
    base('morning',t); crowd('strain',False,t,HS); hero('happy'); k=ez(u*1.05); p=V((HX+1.7,-.6,6.3)).lerp(V((HX+.1,.7,4.65)),k)+V((.35*math.sin(t*7)*(1-k),0,.4*math.sin(t*9)*(1-k))); fly(t,p); BF.scale=(.6,)*3; H.h.rotation_euler=(0,0,.35*(1-k)); cam((HX+.9,lerp(-7.4,-6.4,u),4.7),(HX+.3,1.4,5.0),36,.02,5)
def s10(t,u):
    base('morning',t); crowd('strain',False,t,HS); hero('itch'); H.h.rotation_euler=(0,.05*math.sin(t*24),0); p=H.root.matrix_world.copy() if 0 else V((HX-.5,.84,4.56)); fly(t*.35,p); BF.scale=(.42,)*3; cam((HX+.35-.45,lerp(-3.4,-2.35,ez(u)),4.85),(HX-.5,1.2,4.78),38,.03*math.sin(t*3),5)
def s11(t,u):
    base('morning',t); BF.scale=(1,)*3; crowd(lambda tm,r,i:'shockL' if tm<0 else 'strain',False,0,HS); hero('itch' if t<.35 else 'oops',lean=-.05); k=ez((t-.1)*2.6); H.arm[1].rotation_euler=(lerp(HOLD,-2.05,k),0,lerp(0,-.42,k)); fly(t*.35,V((HX-.22,.86,4.56))); BF.scale=(.42,)*3; cam((HX-1.0,lerp(-9.4,-8.4,u),4.5),(HX-.9,1.5,4.45),36,-.03)
W=[x for s in json.load(open(O+'/rope_words.json'))['shots'] for x in s['words']]; TOT=json.load(open(O+'/rope_words.json'))['total']; import re; nm=lambda x:re.sub("[^a-z']",'',x.lower()); WL=[nm(x[2]) for x in W]
def at(q,o=-.04): q=q.split(); return W[next(i for i in range(len(W)) if WL[i:i+len(q)]==q)][0]+o
T=[(0,s1),(at('reds')-.06,s2),(at('blues'),s3),(at('giant'),s4),(at('and if'),s5),(at('both'),s6),(at('so i'),s7),(at('i sleep'),s8),(at('but today'),s9),(at('my nose'),s10),(W[-1][1]+.05,s11),(TOT,None)]
EV=sc.eevee; EV.taa_render_samples=int(os.environ.get('SPP','12')); EV.use_raytracing=True; EV.ray_tracing_options.resolution_scale='4'
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=int(os.environ.get('PCT','100')); sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95; sc.render.use_persistent_data=True
def go(t,out): i=max(k for k in range(len(T)-1) if T[k][0]<=t+1e-6); a,b=T[i][0],T[i+1][0]; T[i][1](t-a,(t-a)/(b-a)); sc.render.filepath=out; bpy.ops.render.render(write_still=True)
import time; print('SHOTS',[round(a,2) for a,_ in T],flush=True)
if A[0]=='still': # shot numbers, with .5 = how far into the shot
    for x in A[1:]: n=int(float(x)); f=float(x)-n or .5; a,b=T[n-1][0],T[n][0]; t0=time.time(); go(a+(b-a)*f,f'{O}/st/{float(x):05.2f}.jpg'); print('STILL',x,round(time.time()-t0,1),flush=True)
else:
    for f in range(int(A[1]),int(A[2])):
        p=f'{O}/fr2/{f:04d}.jpg'
        if not os.path.exists(p): t0=time.time(); go(f/30,p); f%15 or print('F',f,round(time.time()-t0,1),flush=True)
