import sys,os; sys.path.insert(0,os.environ['OUT']); import lib; from lib import *
A=sys.argv[sys.argv.index('--')+1:]; sc=lib.start(); ROOM,STR=lib.ROOM,lib.STR; pi=math.pi
# ---------- materials
skin=mat('skin',(.86,.55,.38),.7,sss=.1); skin2=mat('skin2',(.33,.17,.1),.7,sss=.08); skin3=mat('skin3',(.9,.6,.48),.7,sss=.1)
wood=mat('wood',(.42,.2,.09),.6,.35,2.2,(1,9,9),.35); woodd=mat('woodd',(.2,.09,.045),.6,.4,2.2,(9,9,1),.35); plas=mat('plas',(.66,.4,.27),.9,.5,3,(1,1,1),.16); knit=mat('knit',(1,.62,.03),.95,.7,30,(1,1,.35),.18); yel=mat('yel',(.95,.6,.05),.9,.25,14,(1,1,1),.12)
quilt=mat('quilt',(.09,.22,.55),.95,.5,9,(1,1,1),.2); quilt2=mat('quilt2',(.4,.08,.2),.95,.5,9,(1,1,1),.2); white=mat('white',(.85,.82,.76),.95,.4,7,(1,1,1),.08); red=mat('red',(.62,.05,.04),.9,.3,12); cur=mat('cur',(.5,.05,.06),.95,.3,10); black=mat('black',(.025,.025,.035),.5); navy=mat('navy',(.05,.08,.28),.85,.2,14); gold=mat('gold',(.85,.5,.12),.3,metal=.9); iron=mat('iron',(.12,.12,.14),.5,metal=.7); cobb=mat('cobb',(.3,.31,.36),.8,1,.75,(1,1,1),.16,'vor'); grass=mat('grass',(.05,.17,.05),.95,.8,6); leaf=mat('leaf',(.05,.2,.07),.9,1,5,var=.4); roof=mat('roof',(.24,.09,.07),.8,.8,3,(1,6,1),.3); stucco=mat('stucco',(.5,.4,.32),.95,.5,4)
lit=mat('lit',(1,.55,.16),emit=3.2); lamp=mat('lamp',(1,.68,.32),emit=7); phone=mat('phone',(.25,.9,1),emit=5); coatm=mat('coat',(.085,.1,.085),.95,.6,5,(1,1,1),.35); ves=mat('ves',(.3,.03,.03),.8,.3,8); hairw=mat('hairw',(.78,.78,.8),.6); teethm=mat('teeth',(.75,.62,.38),.35); nail=mat('nail',(.5,.42,.3),.35); shoe=mat('shoe',(.03,.02,.015),.3)
def gskin(n,spots):
    m=mat(n,(.52,.41,.36),.62,.25,22,(1,1,.6),.13,sss=.12); N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; src=b.inputs['Base Color'].links[0].from_socket; tc=N.new('ShaderNodeTexCoord')
    for p,r,c in spots:
        d=N.new('ShaderNodeVectorMath'); d.operation='DISTANCE'; d.inputs[1].default_value=p; L.new(tc.outputs['Object'],d.inputs[0]); q=N.new('ShaderNodeMapRange'); q.inputs[1].default_value=r*.3; q.inputs[2].default_value=r; q.inputs[3].default_value=.75; q.inputs[4].default_value=0; L.new(d.outputs['Value'],q.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[7].default_value=(*c,1); L.new(q.outputs[0],mx.inputs[0]); L.new(src,mx.inputs[6]); src=mx.outputs[2]
    L.new(src,b.inputs['Base Color']); return m
RD=(.6,.17,.12); gsk=gskin('gsk',[((0,-1.16,-.1),.34,RD),((.95,.12,.05),.42,RD),((-.95,.12,.05),.42,RD),((.31,-.8,-.02),.2,(.3,.16,.2)),((-.31,-.8,-.02),.2,(.3,.16,.2))]); hsk=gskin('hsk',[((1,-.42,.05),.2,RD),((1,-.14,.05),.2,RD),((1,.15,.05),.2,RD),((1,.42,.05),.2,RD)])
# eye shader: rings around local -Y
def eyemat():
    m=bpy.data.materials.new('eye'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.06; tc=N.new('ShaderNodeTexCoord'); nr=N.new('ShaderNodeVectorMath'); nr.operation='NORMALIZE'; L.new(tc.outputs['Object'],nr.inputs[0]); sp=N.new('ShaderNodeSeparateXYZ'); L.new(nr.outputs[0],sp.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=-1; L.new(sp.outputs[1],mu.inputs[0]); rp=N.new('ShaderNodeValToRGB'); r=rp.color_ramp; r.interpolation='EASE'
    r.elements[0].position=.7; r.elements[0].color=(.82,.74,.62,1); r.elements[1].position=.97; r.elements[1].color=(0,0,0,1)
    for p,c in ((.775,(.82,.72,.6,1)),(.79,(.1,.05,.01,1)),(.82,(.75,.36,.03,1)),(.93,(1,.68,.12,1)),(.955,(.02,.01,0,1))): e=r.elements.new(p); e.color=c
    L.new(mu.outputs[0],rp.inputs[0]); L.new(rp.outputs[0],b.inputs['Base Color']); L.new(rp.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.12; m['r']=1; return m,r
EYE,ER=eyemat()
def pupil(k):  # k 0 big .. 1 tiny
    e=sorted(ER.elements,key=lambda x:x.position); e[-2].position=.93+.055*k; e[-1].position=.945+.05*k; e[-3].position=.9+.06*k
class Head:
    def __init__(s,col,sca,par=None):
        s.r=empty(col,par=par); s.r.scale=(sca,)*3; s.v={k:npz(col,'head_'+k,gsk,par=s.r) for k in 'cow'}; s.eye=[ball(col,(k*.31,-.61,.2),.205,EYE,par=s.r,seg=40) for k in (-1,1)]
        s.tee=[box(col,(-.21+.07*i,-.655+.35*(i*.07-.21)**2,-.44+.45*(i*.07-.21)**2),(.062,.04,.1+.02*R.random()),teethm,.014,(0,0,R.uniform(-.1,.1)),s.r) for i in range(7)]
        S=[]
        for i in range(760):
            a=R.uniform(-.25,pi+.25); lat=R.uniform(.02,.62); x=.77*math.cos(a)*math.cos(lat); y=.2+.87*math.sin(a)*math.cos(lat); z=.5+.78*math.sin(lat); l=R.uniform(.5,1.25); o=V((x,y-.18,0)).normalized(); q=[(x,y,z,1.2)]
            for j in range(1,11): t=j/10; w=.06*math.sin(i*7+t*5); q.append((x+o.x*(.1*math.sin(t*2.2)+.02)+w*t,y+o.y*(.12*math.sin(t*2.2)+.02)+w*t*.5,z-l*t**1.25+.05*math.sin(t*3),1.2*(1-t*.75)))
            S.append(q)
        for k in (-1,1):
            for i in range(300):
                x=.07+.46*R.random(); z=.49+.06*math.sin(x*5)-.05*x+R.uniform(-.055,.045); y=-.83+.32*x*x; l=R.uniform(.7,1.25); up=R.uniform(.02,.09); S.append([(k*(x+.17*l*t),y-.085*math.sin(t*2.6),z+up*math.sin(t*2.7)-.05*t*t*l,.62*(1-t*.8)) for t in (0,.17,.34,.5,.67,.84,1)])
        s.hair=curve(col,S,.0066,hairw,s.r,res=1); s.m='c'
    def set(s,m): s.m=m; [setattr(o,'hide_render',k!=m) for k,o in s.v.items()]; [setattr(t,'hide_render',m!='o') for t in s.tee]
    def look(s,x,z): [setattr(e,'rotation_euler',(z,0,x)) for e in s.eye]
def Hand(col,n,sca,mir=False,par=None):
    r=empty(col,par=par); r.scale=(sca,-sca if mir else sca,sca); npz(col,n,hsk,par=r); d=np.load(O+'/'+n+'_n.npz')
    for p,q in zip(d['p'],d['d']): q=V(q).normalized(); up=V((0,0,1)); up=(up-q*up.dot(q)).normalized(); ball(col,V(p)+up*.05+q*.02,.085,nail,(1.25,.8,.4),r,16,Matrix((q,up.cross(q),up)).transposed().to_euler())
    return r
def sleeve(col,p,r,par=None): 
    q=[]; 
    for a,b,ra,rb in zip(p,p[1:],r,r[1:]): q+=[(*(V(a).lerp(V(b),t/7)),(ra+(rb-ra)*t/7)*(1+.07*math.sin(t*2.6+a[2]))) for t in range(7)]
    q.append((*p[-1],r[-1])); return curve(col,[q],1,coatm,par,res=6)
# ---------- sky
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; bg=N['Background']; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sp.inputs[0]); rp=N.new('ShaderNodeValToRGB'); L.new(sp.outputs[2],rp.inputs[0]); e=rp.color_ramp.elements; e[0].position=0; e[0].color=(.05,.12,.5,1); e[1].position=.75; e[1].color=(.006,.015,.13,1); vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=70; L.new(tc.outputs['Generated'],vo.inputs[0]); lt=N.new('ShaderNodeMapRange'); lt.inputs[1].default_value=.03; lt.inputs[2].default_value=.075; lt.inputs[3].default_value=1.6; lt.inputs[4].default_value=0; L.new(vo.outputs['Distance'],lt.inputs[0]); ad=N.new('ShaderNodeMix'); ad.data_type='RGBA'; ad.blend_type='ADD'; ad.inputs[0].default_value=1; L.new(rp.outputs[0],ad.inputs[6]); L.new(lt.outputs[0],ad.inputs[7]); L.new(ad.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=.85
SKY=bpy.data.collections.new('sky'); sc.collection.children.link(SKY)
def halo():
    m=bpy.data.materials.new('halo'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); t=N.new('ShaderNodeTexCoord'); g=N.new('ShaderNodeVectorMath'); g.operation='LENGTH'; L.new(t.outputs['Object'],g.inputs[0]); r=N.new('ShaderNodeValToRGB'); L.new(g.outputs['Value'],r.inputs[0]); E=r.color_ramp.elements; E[0].position=.345; E[0].color=(1,1,1,1); E[1].position=1; E[1].color=(0,0,0,1)
    for p,v in ((.355,.36),(.5,.17),(.7,.05)): q=E.new(p); q.color=(v,v,v,1)
    em=N.new('ShaderNodeEmission'); cr=N.new('ShaderNodeValToRGB'); L.new(g.outputs['Value'],cr.inputs[0]); cr.color_ramp.elements[0].position=.345; cr.color_ramp.elements[0].color=(1,.97,.85,1); cr.color_ramp.elements[1].position=.36; cr.color_ramp.elements[1].color=(.25,.45,1,1); L.new(cr.outputs[0],em.inputs[0]); em.inputs[1].default_value=1.5; tr=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); L.new(r.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(em.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0]); m.surface_render_method='BLENDED'; return m
me=bpy.data.meshes.new('mo'); me.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)]); MOON=obj('moon',me,SKY,halo()); MOON.visible_shadow=False
cd=bpy.data.cameras.new('c'); CAM=bpy.data.objects.new('c',cd); sc.collection.objects.link(CAM); sc.camera=CAM; cd.clip_end=900
def cam(p,to,lens=40,roll=0,f=0): CAM.location=p; q=(V(to)-V(p)).to_track_quat('-Z','Y'); CAM.rotation_euler=(q.to_matrix()@Matrix.Rotation(roll,3,'Z')).to_euler(); cd.lens=lens; cd.dof.use_dof=f>0; cd.dof.aperture_fstop=f or 9; cd.dof.focus_distance=(V(to)-V(p)).length
def moon(p,s): MOON.location=p; MOON.scale=(s,)*3; MOON.rotation_euler=(CAM.location-V(p)).to_track_quat('Z','Y').to_euler()
# ---------- bedroom
for i in range(12): box(ROOM,(-8.6+i*1.56,-5,-.1),(1.5,24,.2),mat(f'pl{i%4}',(.36+.05*(i%4),.17+.02*(i%3),.08),.5,.35,1.6,(9,1,9),.35),.03)
WX,Z0,Z1=3.3,5.3,12.2
for l,s in (((-6.2,6,7),(5.8,.6,14)),((6.2,6,7),(5.8,.6,14)),((0,6,2.6),(6.6,.6,5.4)),((0,6,13.2),(6.6,.6,2)),((-9.2,-5,7),(.4,24,14)),((9.2,-5,7),(.4,24,14))): box(ROOM,l,s,plas,.02)
for x in (-WX,WX): box(ROOM,(x,5.75,8.7),(.5,.9,7.4),wood,.08)
for z in (Z0-.05,Z1+.05): box(ROOM,(0,5.6,z),(7.6,1.3,.45),wood,.1)
for x in (-8.6,8.6,-5.6,5.6): box(ROOM,(x,5.6,7),(.5,.4,14),woodd,.05)
box(ROOM,(0,5.5,13.9),(18,.7,.6),woodd,.05)
for k in (-1,1):
    S=[[(k*(3.5+.36*j)+.12*math.sin(j*2),5.05+.22*math.sin(j*2.4),z*.8+4.1,1+.2*math.sin(j)) for z in range(0,11)] for j in range(6)]; curve(ROOM,S,.27,cur,res=3)
box(ROOM,(0,4.95,12.75),(12,.3,.3),gold,.12)
# bed
box(ROOM,(0,5.0,2.6),(6,.45,4.4),wood,.15); [ball(ROOM,(k*3,5,5),.42,wood) for k in (-1,1)]; [cyl(ROOM,(k*3,5,0),(k*3,5,4.8),.28,.28,wood) for k in (-1,1)]; [cyl(ROOM,(k*3,-3.6,0),(k*3,-3.6,2.8),.28,.28,wood) for k in (-1,1)]; [ball(ROOM,(k*3,-3.6,3),.42,wood) for k in (-1,1)]; box(ROOM,(0,-3.6,1.6),(6,.4,1.6),wood,.12); box(ROOM,(0,.7,1.3),(5.5,8.4,1.2),white,.3); PIL=box(ROOM,(0,4.2,2.6),(3.8,1.0,2.2),white,.45,(-.25,0,0))
def blanket(m):
    n,k=60,70; vs=[]; fs=[]
    for j in range(k+1):
        for i in range(n+1):
            u=i/n*2-1; t=j/k; x=u*3.35; y=-3.3+t*6.7; e=abs(u); z=2.18+.95*math.exp(-(x/1.5)**2)*(.35+.65*t)+.75*max(0,t-.72)/.28*math.exp(-(x/2.1)**4)-1.5*max(0,e-.86)/.14*1.0; z+=.07*math.sin(x*3.1+y*1.7)*math.sin(y*2.3-x)+.05*math.sin(x*7+y*3)
            z-=.07*(max(0,1-abs((x/1.1)%1-.5)*-1-1.4)+0); vs.append((x,y,z))
    for j in range(k):
        for i in range(n): a=j*(n+1)+i; fs.append((a,a+1,a+n+2,a+n+1))
    me=bpy.data.meshes.new('bl'); me.from_pydata(vs,[],fs); me.shade_smooth(); me.materials.append(m); me.materials.append(mat(m.name+'p',(.75,.52,.12) if m is quilt else (.75,.4,.35),.95,.5,9,var=.2)); me.materials.append(mat(m.name+'q',(.16,.42,.62) if m is quilt else (.6,.16,.2),.95,.5,9,var=.2))
    for p in me.polygons: a,b=int((p.center.x+20)/1.1),int((p.center.y+20)/1.1); p.material_index=0 if (a+b)%2 else 1+(a*3+b)%2
    o=obj('bl',me,ROOM); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.22; return o
B1,B2=blanket(quilt),blanket(quilt2)
# side things: nightstand lamp, shelf with books and jars, poster, toy
box(ROOM,(5.2,3.9,1.4),(2.2,1.9,2.8),woodd,.1); cyl(ROOM,(5.2,3.9,2.8),(5.2,3.9,3.9),.18,.1,gold); cyl(ROOM,(5.2,3.9,3.7),(5.2,3.9,5),.75,.45,mat('shade',(1,.6,.25),emit=2.6)); LAMP=light(ROOM,(5.2,3.3,5),(0,0,3),260,(1,.55,.22),.5,'POINT')
for z in (7.2,9.6):
    for k in (-1,1):
        box(ROOM,(k*7.3,5.2,z),(3,1.1,.22),wood,.05); x=k*7.3-1.3
        while x<k*7.3+1.2: ww=R.uniform(.2,.42); h=R.uniform(.9,1.5); box(ROOM,(x+ww/2,5.2,z+.1+h/2),(ww*.92,.8,h),mat(f'bk{R.randrange(6)}',[(.5,.08,.06),(.08,.25,.35),(.65,.42,.1),(.1,.28,.14),(.35,.14,.35),(.6,.5,.38)][R.randrange(6)],.7),.03,(0,R.choice((0,0,0,.08)),0)); x+=ww+.02
box(ROOM,(-5.4,3.9,1.2),(2.3,1.9,2.4),woodd,.1); ball(ROOM,(-5.4,3.7,3.2),.62,mat('bear',(.4,.2,.1),.95,.8,12)); ball(ROOM,(-5.4,3.6,4.15),.5,MT['bear']); [ball(ROOM,(-5.4+k*.38,3.6,4.6),.18,MT['bear']) for k in (-1,1)]; [ball(ROOM,(-5.4+k*.17,3.13,4.25),.06,black) for k in (-1,1)]; ball(ROOM,(-5.4,3.13,4.05),.09,black)
# bulbs over the window
S=[(-3.6+.36*i,5.1,12.3-.5*math.sin(pi*(i%5)/5)) for i in range(21)]; curve(ROOM,[S],.03,black); [ball(ROOM,(x,5.05,z-.14),.12,mat(f'bu{i%3}',[(1,.35,.15),(1,.75,.25),(.35,.8,1)][i%3],emit=6),seg=12) for i,(x,_,z) in enumerate(S)]
DU=[ball(ROOM,(R.uniform(-5,5),R.uniform(-6,4),R.uniform(3,12)),R.uniform(.004,.009),mat("dust",(1,.8,.5),emit=2.5),seg=6) for _ in range(90)]
# ---------- people
def smooth(q,k=7):
    P=[np.array(x,float) for x in q]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for j in range(k): t=j/k; o.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o+[tuple(P[-2])]
def cap_(p):
    h=p.h; box(ROOM,(0,0,1.18),(1.5,1.5,.42),mat('cuff',(.95,.9,.8),.95,.8,24),.18,par=h,seg=5); q=[(0,0,1.3,.72),(0,.02,1.7,.62),(.12,.05,2.05,.46),(.42,.05,2.25,.3),(.8,0,2.15,.2),(1.02,-.05,1.85,.13)]; q=smooth(q); curve(ROOM,[q],1,knit,h,res=8); ball(ROOM,(1.05,-.06,1.6),.24,MT['cuff'],par=h)
MI=Person(ROOM,skin,yel,yel,('squeeze','peek','shock','scream','sleep')); cap_(MI); [ball(ROOM,(0,-.55,z),.09,white,par=MI.root) for z in (2.5,3,3.5)]
for i in range(5): box(ROOM,(-.52+.26*i,-.6,.98),(.3,.18,.34),mat('hr',(.5,.17,.03),.8,.4,9,(4,4,1)),.08,(0,.25*(i%2*2-1),0),MI.h)
def dexhair(p,col):
    m=mat('dh',(.03,.022,.03),.55,.3,8); box(col,(0,.08,1.2),(1.42,1.4,.5),m,.2,par=p.h); box(col,(0,.5,.8),(1.42,.6,1),m,.2,par=p.h)
    for i in range(16): a=R.uniform(0,6.28); r=R.uniform(.1,.6); cyl(col,(r*math.cos(a),r*math.sin(a),1.3),(r*math.cos(a)*1.7,r*math.sin(a)*1.7-.12,1.75+R.uniform(0,.3)),.24,.03,m,p.h,10)
    for i in range(4): cyl(col,(-.5+.33*i,-.55,1.32),(-.42+.33*i,-.78,.98),.2,.03,m,p.h,10)
DX=Person(ROOM,skin2,red,black,('grin','shock')); dexhair(DX,ROOM)
def ph(p): e=empty(p.root.users_collection[0],(0,-.62,-1.6),p.arm[1]); c=p.root.users_collection[0]; box(c,(0,0,0),(.8,.12,1.3),black,.08,par=e); box(c,(0,.07,0),(.68,.02,1.16),phone,.02,par=e); return e
PH=ph(DX); PL=light(ROOM,(0,0,0),(0,0,1),40,(.3,.85,1),.3,'POINT')
G=Head(ROOM,3.45); HO=Hand(ROOM,'h_open',2.0); SL=empty(ROOM); SV=sleeve(ROOM,[(-1.1,0,0),(-5,0,2.2),(-9,0,5)],[.75,1.1,1.5],SL); HS=[Hand(ROOM,'h_sill',1.55,k<0) for k in (-1,1)]; COL=npz(ROOM,'coat',coatm,loc=(0,13.6,-27.2),sca=(1.62,)*3)
# ---------- street
X=200; box(STR,(X,20,-.5),(160,140,1),cobb,0)
def house(x,y,wd,h,rot,c,seed=0,face=-1):
    r=empty(STR,(x,y,0)); r.rotation_euler=(0,0,rot); m=mat(f'st{c}',[(.5,.4,.32),(.42,.24,.18),(.34,.38,.42),(.55,.45,.26)][c],.95,.5,3); d=wd*.9; box(STR,(0,0,h/2),(wd,d,h),m,.05,par=r); rh=wd*.62
    me=bpy.data.meshes.new('rf'); a,b=wd/2+.6,d/2+.6; me.from_pydata([(-a,-b,h-.3),(a,-b,h-.3),(0,-b,h+rh),(-a,b,h-.3),(a,b,h-.3),(0,b,h+rh)],[],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)]); q=obj('rf',me,STR,roof,par=r); s=q.modifiers.new('s','SOLIDIFY'); s.thickness=.3; g=bpy.data.meshes.new('g'); a-=.75; g.from_pydata([(-a,-d/2-.65,h-.2),(a,-d/2-.65,h-.2),(0,-d/2-.65,h+rh-.75)],[],[(0,1,2)]); obj('g',g,STR,m,par=r)
    for z in (.3,h*.5,h-.1): box(STR,(0,-d/2-.1,z),(wd+.2,.35,.4),woodd,.04,par=r)
    for i in (-1,-.33,.33,1): box(STR,(i*wd/2*.97,-d/2-.1,h/2),(.35,.35,h),woodd,.04,par=r)
    for z in (h*.26,h*.74):
        for i in (-.66,0,.66):
            if z<h*.5 and i==0: box(STR,(0,-d/2-.12,h*.2),(1.9,.3,h*.4),wood,.05,par=r); continue
            on=(seed*7+int(i*3)+int(z))%3>0; box(STR,(i*wd/2,-d/2-.1,z),(1.5,.25,2),lit if on else mat('dk',(.03,.05,.12),.15),.02,par=r); [box(STR,(i*wd/2+u,-d/2-.27,z+v),(a_,.1,b_),woodd,.02,par=r) for u,v,a_,b_ in ((0,0,.1,2),(0,0,1.5,.1),(-.8,0,.14,2.3),(.8,0,.14,2.3),(0,-1.1,1.9,.2),(0,1.1,1.8,.14))]
    cyl(STR,(wd*.27,1,h),(wd*.27,1,h+rh*1.05),.55,.5,mat('ch',(.28,.14,.11),.9,.8,2),r,8); return r
for i,(x,y,wd,h,ro,c) in enumerate(((13,2,10,11,-1.25,0),(-15,2,10,10,1.3,1),(-14,14,9,12,1.35,2),(17,15,10,10,-1.3,3),(-17,27,11,11,1.2,3),(18,29,10,13,-1.2,1),(-9,42,10,10,.5,0),(5,48,11,12,0,2),(18,44,10,10,-.5,0),(-28,38,12,12,.8,1),(32,38,12,12,-.8,2),(-24,8,10,9,1.3,0),(28,6,10,10,-1.3,1))): house(X+x,y,wd,h,ro,c,i)
for x,y,s in ((-9,20,1.4),(11,24,1.2),(-22,18,1.8),(24,22,1.8),(-4,55,2),(13,58,2.2),(-34,30,2.4),(38,28,2.4)):
    cyl(STR,(X+x,y,0),(X+x+.3,y,4*s),.5*s,.3*s,woodd,seg=10); [ball(STR,(X+x+R.uniform(-1.6,1.6)*s,y+R.uniform(-1.2,1.2)*s,(4.4+R.uniform(0,2.6))*s),R.uniform(1.1,1.7)*s,leaf,seg=14) for _ in range(7)]
def lpost(x,y): cyl(STR,(X+x,y,0),(X+x,y,5.6),.17,.12,iron); box(STR,(X+x,y,6),(.62,.62,.9),lamp,.05); [box(STR,(X+x+a*.33,y+b*.33,6),(.08,.08,1),iron,.01) for a in (-1,1) for b in (-1,1)]; cyl(STR,(X+x,y,6.45),(X+x,y,7),.55,.05,iron,seg=4); light(STR,(X+x,y-.8,5.6),(0,0,0),420,(1,.55,.2),.4,'POINT')
for p in ((-6.5,-1),(7,9),(-7,19)): lpost(*p)
GB=empty(STR,(X,8,0)); npz(STR,'coat',coatm,par=GB); [cyl(STR,(k*1.1,.7,.6),(k*1.1,.7,6),.75,.95,black,GB) for k in (-1,1)]; [ball(STR,(k*1.1,-.1,.55),1,shoe,(.95,1.9,.6),GB) for k in (-1,1)]; [ball(STR,(.0,-1.72-.1*i,12.6+i*1.35),.2,gold,par=GB) for i in range(4)]
AR=[]
for k in (-1,1): AR.append(sleeve(STR,[(k*3.5,-.6,18.4),(k*4.3,-2.2,14),(k*3.4,-6.2,11.6)],[1.45,1.15,.8],GB)); q=Hand(STR,'h_sill',1.9,k>0,GB); q.location=(k*3.3,-7.3,11.2); q.rotation_euler=(0,.25,-pi/2); AR.append(q)
G2=Head(STR,2.2,GB); G2.r.location=(0,-2.3,22.9); GH=Hand(STR,'h_grip',2.25,True); GH2=Hand(STR,'h_open',1.7); GH3=Hand(STR,'h_open',1.7,True)
MA=Person(STR,skin3,navy,black,('chew','shock','smug') [:2]); h=MA.h; cyl(STR,(0,0,1.2),(0,0,1.32),1.15,1.15,black,h,32); cyl(STR,(0,0,1.3),(0,0,2.5),.66,.74,black,h,32); cyl(STR,(0,0,1.32),(0,0,1.62),.69,.7,red,h,32); [curve(STR,[[(0,-.72,.42,.5),(k*.25,-.76,.38,1),(k*.5,-.74,.42,.8),(k*.68,-.68,.56,.2)]],.13,white,h) for k in (-1,1)]; curve(STR,[[(-.7,-.56,3.9),(-.35,-.62,3.35),(0,-.64,3.15),(.35,-.62,3.35),(.7,-.56,3.9)]],.07,gold,MA.root); ball(STR,(0,-.68,3.05),.24,gold,(1,.4,1),MA.root)
BU=empty(STR); 
for z,r_,m,q in ((.0,.62,mat('bun',(.75,.38,.12),.5,.1,5),.32),(.2,.66,mat('pat',(.2,.08,.04),.9,.9,6),.2),(.3,.7,mat('che',(1,.55,.05),.4),.07),(.38,.7,mat('let',(.2,.5,.06),.6,.8,6),.1),(.5,.64,MT['bun'],.5)): ball(STR,(0,0,z),r_,m,(1,1,q/r_*.8),BU)
[ball(STR,(.45*math.cos(i*2.4)*(i/14)**.5,.45*math.sin(i*2.4)*(i/14)**.5,.88-.14*(i/14)),.045,white,(1,1,.6),BU,8) for i in range(14)]
DS=Person(STR,skin2,red,black,('shock','grin')); dexhair(DS,STR); PS=ph(DS); PLS=light(STR,(0,0,0),(0,0,1),60,(.3,.85,1),.3,'POINT')
# ---------- lights
K1=light(ROOM,(-5,-9,9),(0,4,5),420,(1,.62,.36),3); K2=light(ROOM,(1,8.2,13.5),(0,3,4),500,(.35,.55,1),3); GF=light(ROOM,(-3,.5,7.5),(0,8,9.3),130,(1,.66,.4),1.6); GR=light(ROOM,(7,13,14),(0,10,9),1500,(.35,.55,1),3)
SUN=light(STR,(X-14,30,40),(X,0,5),1.5,(.4,.58,1),.06,'SUN'); S1=light(STR,(0,0,0),(0,0,1),3000,(1,.6,.33),4); S2=light(STR,(0,0,0),(0,0,1),3000,(.35,.55,1),4)
def put(l,p,to,e): l.location=p; l.rotation_euler=(V(to)-V(p)).to_track_quat('-Z','Y').to_euler(); l.data.energy=e
def ez(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def lerp(a,b,u): return a+(b-a)*u
# ---------- shots: f(t seconds in shot, u 0..1)
def room(who,blk):
    sc.view_layers[0].layer_collection.children['room'].exclude=False; sc.view_layers[0].layer_collection.children['str'].exclude=True
    show(MI.root,who is MI); show(DX.root,who is DX); PL.hide_render=who is not DX; B1.hide_render=blk is not B1; B2.hide_render=blk is not B2; show(HO,0); show(SL,0); [show(h_,0) for h_ in HS]; show(G.r,1); COL.hide_render=False; COL.location=(0,13.6,-28.4); who.root.location=(0,3.1,.5); who.root.rotation_euler=(0,0,0); who.h.rotation_euler=(0,0,0); G.r.location=(0,10.4,8.6); G.r.rotation_euler=(0,0,0); [setattr(a,'rotation_euler',(-1.3,0,k*-.5)) for a,k in zip(who.arm,(1,-1))]; [setattr(l,'rotation_euler',(-1.45,0,0)) for l in who.leg]; pupil(.35); GF.data.energy=130; K1.data.energy=420
def sill(): [show(h_,1) for h_ in HS]; [(setattr(h_,'location',(k*2.35,7.3,5.75)),setattr(h_,'rotation_euler',(0,.12,-pi/2))) for h_,k in zip(HS,(-1,1))]
def street(arms=0):
    sc.view_layers[0].layer_collection.children['room'].exclude=True; sc.view_layers[0].layer_collection.children['str'].exclude=False
    for o in (GB,GH,GH2,GH3,MA.root,DS.root,BU): show(o,0)
    show(GB,1); [show(a_,arms) for a_ in AR]; GB.location=(X,8,0); GB.rotation_euler=(0,0,0); PLS.hide_render=True; G2.r.rotation_euler=(0,0,0); pupil(.35)
def s1(t,u):
    room(MI,B1); MI.face('squeeze'); sill(); G.set('c'); G.r.location=(lerp(-1.3,0,ez(u*1.6)),10.4,8.5); G.r.rotation_euler=(.12,0,lerp(-.25,0,ez(u*1.6))); G.look(-.1+.2*u,.34); MI.h.rotation_euler=(0,0,.02*math.sin(t*40)); cam((.2,lerp(-10.5,-9.3,u),lerp(5.6,5.9,u)),(0,5,6.6),37); moon((-19,75,42),15)
def s2(t,u):
    street(1); G2.set('c'); GB.location=(X-5.2,12,0); GB.rotation_euler=(.2+.1*ez(u),0,1.05); G2.r.rotation_euler=(.22,0,-.25); G2.look(.25,.25); cam((X-1,-19+u,2.2),(X+.3,8,13.4),29); moon((X-31,130,79),25); put(S1,(X+6,-4,8),(X-3,8,17),3800); put(S2,(X-16,22,26),(X-3,10,20),9000); show(MA.root,0)
def s3(t,u):
    room(MI,B1); MI.face('squeeze'); sill(); G.set('c'); G.r.location=(0,10-.5*u,8.3); G.r.rotation_euler=(.1,.05*math.sin(t*3),.1*math.sin(t*4)); G.look(lerp(-.5,.45,ez(u*1.3)),.2); cam((.9,-2.4+.7*u,7.4),(0,8,8.6),40,0,2.8); moon((-26,75,40),13)
def s4(t,u):
    room(MI,B1); MI.face('squeeze'); G.set('c'); G.r.location=(.4,9.6,9.2); G.r.rotation_euler=(.35,0,.05); G.look(0,.5); MI.h.rotation_euler=(-.04,0,.035*math.sin(t*46)); cam((1.0,lerp(-3.2,-2.5,u),4.7),(.05,3.1,5.45),40,.03,2.4); moon((-30,75,45),13)
def s5(t,u):
    room(MI,B1); MI.face('squeeze' if t<.28 else 'peek'); G.set('c'); G.r.location=(.4,9.6,9.2); G.r.rotation_euler=(.35,0,.05); G.look(0,.5); MI.h.rotation_euler=(-.05,.06*ez(u*2),-.08*ez(u*2)); cam((-.6,lerp(-1.5,-1.05,u),5.3),(0,3.1,5.3),42,-.04,2.2); moon((-30,75,45),13)
def s6(t,u):
    room(MI,B1); show(MI.root,0); w_=t>.26; G.set('w' if w_ else 'c'); G.r.location=(0,9.4,8.4); G.r.rotation_euler=(.12,0,.12); G.look(.08,.12); pupil(.05 if t<.26 else lerp(.05,1,ez((t-.26)*7))); cam((-.35,lerp(1.4,2.5,ez(u)),9.2),(-.75,7,9.15),42,.05,3); moon((-30,75,50),13); GF.data.energy=170
def s7(t,u):
    room(MI,B1); MI.face('shock' if t<.18 else 'scream'); G.set('o'); G.r.location=(-.9,9.7,8.9); G.r.rotation_euler=(.2,.08,.1); G.look(0,.35); k=ez(u*1.25); show(HO,1); show(SL,1); p=V((2.6,8.2,12.3)).lerp(V((1.95,2.6,9.35)),k); r_=Euler((.35,.8,-2.25)); HO.location=p; HO.rotation_euler=r_; SL.location=p; SL.rotation_euler=r_; SL.scale=(1.25,)*3; MI.h.rotation_euler=(-.12*k,0,.05*math.sin(t*40)); [setattr(a,'rotation_euler',(-2.75+.2*math.sin(t*30),0,q*-.15)) for a,q in zip(MI.arm,(1,-1))]; cam((-.5+.05*math.sin(t*50)*k,lerp(-6.6,-5.7,u),4.5),(.25,3.6,6.9),36); moon((-30,75,45),13)
def s8(t,u):
    room(DX,B2); DX.face('grin'); G.set('c'); G.r.location=(lerp(5.4,2.5,ez(u*1.3)),10.2,lerp(8.0,8.7,ez(u))); G.r.rotation_euler=(.15,.22,-.2); G.look(-.35,.3); COL.location=(5,13.6,-28.4); GF.data.energy=200; DX.h.rotation_euler=(.16,0,.05*math.sin(t*6)); DX.arm[1].rotation_euler=(-1.5,0,-.5); DX.arm[0].rotation_euler=(-1.45,0,.55); PH.location=(-.35,-.05,-1.85); PH.rotation_euler=(.75,0,.35); PL.location=(.3,1.1,4.7); PL.data.energy=45+9*math.sin(t*22); K1.data.energy=130; cam((-1.1,lerp(-4.6,-3.8,u),5.5),(.45,3.1,5.95),38,.03,3.2); moon((-13,75,44),12)
def grip(p,wr,tilt=0): show(GH,1); GH.location=wr; GH.rotation_euler=Matrix(((-1,0,0),(0,0,1),(0,-1,0))).transposed().to_euler() if 0 else Matrix(((-1,0,0),(0,0,1),(0,1,0))).to_euler(); return V(wr)+2.25*V((-1.08,-.52,0))
def arm(wr,sh):
    for o in list(bpy.data.objects):
        if o.name.startswith('ARM'): bpy.data.objects.remove(o)
    w_=V(wr)+V((1.2,0,0)); e_=w_.lerp(V(sh),.45)+V((2.2,0,-2.6)); o=sleeve(STR,[w_,e_,V(sh)],[.72,1.15,1.4]); o.name='ARM'
def held(P,c,sw):
    show(P.root,1); P.root.location=V(c)+V((0,0,-2.75)); P.root.rotation_euler=(0,sw,0)
def s9(t,u):
    street(); G2.set('c'); G2.r.rotation_euler=(.25,0,-.12); G2.look(-.35,.35); z=lerp(12,16.6,ez(t*2.6)); wr=(X-.9,-.6,z); c=grip(DS,wr); arm(wr,(X+4,8,18)); held(DS,c,.1*math.sin(t*7)); DS.face('shock'); [setattr(a,'rotation_euler',(.3*math.sin(t*19+k),k*-(2.2+.25*math.sin(t*16)),0)) for a,k in zip(DS.arm,(-1,1))]; [setattr(l,'rotation_euler',(.6*math.sin(t*17+k*1.6),0,0)) for l,k in zip(DS.leg,(-1,1))]; PLS.hide_render=False; PS.rotation_euler=(0,0,pi); PLS.location=c+V((.9,-2,3.4)); cam((X-1.6,-15.5+.8*u,14.4),(X-1.1,3,18.9),35); moon((X-27,140,72),21); put(S1,(X+5,-11,12),(X,2,19),2300); put(S2,(X-10,16,27),(X,3,20),6500)
def burg(P,y=-1.45,z=2.75): show(BU,1); BU.parent=P.root; BU.location=(0,y,z); BU.scale=(1.0,)*3; [setattr(a,'rotation_euler',(-1.2,0,k*-.62)) for a,k in zip(P.arm,(-1,1))]
def s10(t,u):
    street(); show(GB,0); show(MA.root,1); MA.face('chew'); MA.root.location=(X+.5,-2,0); MA.root.rotation_euler=(0,0,-.1); MA.h.rotation_euler=(.05*math.sin(t*20),0,.03*math.sin(t*9)); burg(MA); show(GH2,1); k=ez(u*1.1); GH2.location=(X+2.6,1.4,lerp(12.5,9.4,k)); GH2.rotation_euler=(0,1.25,2.6); GH2.scale=(2.2,)*3; cam((X-.5,lerp(-10.5,-9.7,u),4.3),(X+.4,-2,5.0),38,0,3.5); moon((X-32,130,43),16); put(S1,(X-4,-8,6),(X,-2,4),330); put(S2,(X+5,4,10),(X,-2,5),900)
def s11(t,u):
    street(); a=t>.95; G2.set('o' if a else 'c'); G2.r.rotation_euler=(.22+.06*u,0,.22); G2.look(-.42,.4); z=lerp(14.6,16.1,ez(u)); wr=(X+.35,-2.6,z); c=grip(MA,wr); arm(wr,(X+4,8,18)); held(MA,c,.04*math.sin(t*5)); MA.h.rotation_euler=(.05*math.sin(t*20),0,.35*ez((t-.9)*4)); MA.face('chew' if t<1.25 else 'shock'); burg(MA,-1.45,2.75); [setattr(l,'rotation_euler',(.25*math.sin(t*9+k*1.6),0,0)) for l,k in zip(MA.leg,(-1,1))]; cam((X-1.1,-15.8+1.8*ez(u),17.4),(X-.75,0,19.9),40); moon((X-24,140,66),19); put(S1,(X-6,-13,15),(X-1,-3,20),2100); put(S2,(X+9,14,27),(X,3,21),6500)
T=[(0,s1),(.82,s2),(1.5,s3),(2.08,s4),(3.05,s5),(3.8,s6),(4.62,s7),(5.56,s8),(6.52,s9),(7.86,s10),(8.62,s11),(10.504,None)]
vs=sc.view_settings; sc.display_settings.display_device='sRGB'; vs.view_transform='Khronos PBR Neutral'; vs.exposure=.5
EV=sc.eevee; EV.taa_render_samples=int(os.environ.get('SPP','12')); EV.use_raytracing=True; EV.ray_tracing_options.resolution_scale='4'; EV.use_shadow_jitter_viewport=False
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=int(os.environ.get('PCT','100')); sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=95; sc.render.use_persistent_data=True
def go(t,out):
    i=max(k for k in range(len(T)-1) if T[k][0]<=t+1e-6); a,b=T[i][0],T[i+1][0]; T[i][1](t-a,(t-a)/(b-a)); [setattr(d,'location',(d.location.x,d.location.y,3+((k*1.37+t*.35)%9))) for k,d in enumerate(DU)]; sc.render.filepath=out; bpy.ops.render.render(write_still=True)
import time
if A[0]=='still':
    for x in A[1:]: t0=time.time(); go(float(x),f'{O}/st/{float(x):05.2f}.jpg'); print('STILL',x,round(time.time()-t0,1),flush=True)
else:
    for f in range(int(A[1]),int(A[2])):
        p=f'{O}/fr/{f:04d}.jpg'
        if not os.path.exists(p): t0=time.time(); go(f/30,p); f%15 or print('F',f,round(time.time()-t0,1),flush=True)
