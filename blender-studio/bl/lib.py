import bpy,numpy as np,os,math,random
from mathutils import Vector as V,Matrix,Euler
O=os.environ['OUT']; R=random.Random(4); sc=None
def start():
    global sc,ROOM,STR
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='BLENDER_EEVEE'
    ROOM=bpy.data.collections.new('room'); STR=bpy.data.collections.new('str'); sc.collection.children.link(ROOM); sc.collection.children.link(STR); return sc
MT={}
def mat(n,c,r=.75,bump=0,scale=8,stretch=(1,1,1),var=.12,kind='noise',emit=0,sss=0,metal=0,coord='Object'):
    if n in MT: return MT[n]
    m=bpy.data.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=.3
    if emit: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=emit
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(.3,.12,.08)
    if bump:
        t=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch; L.new(t.outputs[coord],mp.inputs[0])
        if kind=='vor':
            x=N.new('ShaderNodeTexVoronoi'); x.feature='DISTANCE_TO_EDGE'; x.inputs['Scale'].default_value=scale; rr=N.new('ShaderNodeValToRGB'); rr.color_ramp.elements[0].color=(.25,.25,.25,1); rr.color_ramp.elements[1].position=.12; L.new(x.outputs['Distance'],rr.inputs[0]); f=rr.outputs[0]; fc=f
            x2=N.new('ShaderNodeTexVoronoi'); x2.inputs['Scale'].default_value=scale; L.new(mp.outputs[0],x2.inputs[0]); s2=N.new('ShaderNodeSeparateColor'); L.new(x2.outputs['Color'],s2.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; mu.inputs[1].default_value=.35; mu.inputs[2].default_value=.7; L.new(s2.outputs[0],mu.inputs[0]); m3=N.new('ShaderNodeMath'); m3.operation='MULTIPLY'; L.new(mu.outputs[0],m3.inputs[0]); L.new(fc,m3.inputs[1]); fc=m3.outputs[0]
        else:
            x=N.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=scale; x.inputs['Detail'].default_value=5; f=x.outputs[0]; fc=None
        L.new(mp.outputs[0],x.inputs[0]); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.08; L.new(f,bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
        rp=N.new('ShaderNodeValToRGB'); lo,hi=(0,1) if fc else (.3,.7); rp.color_ramp.elements[0].position=lo; rp.color_ramp.elements[1].position=hi; rp.color_ramp.elements[0].color=(*[v*(1-var*(2.6 if fc else 1.6)) for v in c],1); rp.color_ramp.elements[1].color=(*[min(1,v*(1+var)) for v in c],1); L.new(fc or f,rp.inputs[0]); L.new(rp.outputs[0],b.inputs['Base Color'])
    MT[n]=m; return m
def obj(n,me,col,mt=None,loc=(0,0,0),rot=(0,0,0),sca=(1,1,1),par=None):
    o=bpy.data.objects.new(n,me); col.objects.link(o); o.location=loc; o.rotation_euler=rot; o.scale=sca; o.parent=par
    if mt and me: (me.materials.append(mt) if not me.materials else None)
    return o
def box(col,loc,size,mt,bev=.06,rot=(0,0,0),par=None,n='b',seg=3):
    x,y,z=[a/2 for a in size]; me=bpy.data.meshes.new(n); v=[(i*x,j*y,k*z) for i in (-1,1) for j in (-1,1) for k in (-1,1)]; me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); me.shade_smooth(); o=obj(n,me,col,mt,loc,rot,(1,1,1),par)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=min(bev,min(size)*.49); b.segments=seg; b.harden_normals=True
    return o
def ball(col,loc,r,mt,sca=(1,1,1),par=None,seg=24,rot=(0,0,0)):
    import bmesh; me=bpy.data.meshes.new('s'); b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=seg,v_segments=seg//2,radius=r); b.to_mesh(me); b.free(); me.shade_smooth(); return obj('s',me,col,mt,loc,rot,sca,par)
def cyl(col,a,b,r1,r2,mt,par=None,seg=20,bev=0):
    import bmesh; a,b=V(a),V(b); d=b-a; me=bpy.data.meshes.new('c'); k=bmesh.new(); bmesh.ops.create_cone(k,cap_ends=True,segments=seg,radius1=r1,radius2=r2,depth=d.length); k.to_mesh(me); k.free(); me.shade_smooth(); o=obj('c',me,col,mt,(a+b)/2,d.to_track_quat('Z','Y').to_euler(),(1,1,1),par)
    w=o.modifiers.new('b','BEVEL'); w.width=bev or min(r1 or r2,r2 or r1)*.12+.004; w.segments=2; w.harden_normals=True; return o
def curve(col,splines,rad,mt,par=None,n='cv',res=2):
    c=bpy.data.curves.new(n,'CURVE'); c.dimensions='3D'; c.bevel_depth=rad; c.bevel_resolution=res; c.use_fill_caps=True
    for p in splines:
        s=c.splines.new('POLY'); s.points.add(len(p)-1)
        for q,pt in zip(s.points,p): q.co=(*pt[:3],1); q.radius=pt[3] if len(pt)>3 else 1
        s.use_smooth=True
    return obj(n,c,col,mt,par=par)
def npz(col,n,mt,**k):
    if n not in bpy.data.meshes:
        d=np.load(O+'/'+n+'.npz'); m=bpy.data.meshes.new(n); m.from_pydata(d['v'].tolist(),[],d['f'].tolist()); m.shade_smooth()
    return obj(n,bpy.data.meshes[n],col,mt,**k)
def empty(col,loc=(0,0,0),par=None,n='e'): return obj(n,None,col,None,loc,par=par)
def light(col,loc,to,e,c,size=2,kind='AREA'):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=c
    if kind=='AREA': l.size=size
    elif kind=='SUN': l.angle=size
    else: l.shadow_soft_size=size
    o=obj('l',l,col,None,loc); o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler(); return o
FM={}
def facemat(n):
    if n in FM: return FM[n]
    m=bpy.data.materials.new('f_'+n); m.use_nodes=True; N=m.node_tree.nodes; t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(O+f'/f_{n}.png'); t.extension='CLIP'; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.7; b.inputs['Specular IOR Level'].default_value=.1; m.node_tree.links.new(t.outputs[0],b.inputs['Base Color']); m.node_tree.links.new(t.outputs[1],b.inputs['Alpha']); m.surface_render_method='DITHERED'; FM[n]=m; return m
class Person:
    def __init__(s,col,skin,shirt,pants,faces,scale=1):
        s.root=empty(col); s.root.scale=(scale,)*3; s.h=empty(col,(0,0,4.05),s.root); s.head=box(col,(0,0,.64),(1.28,1.28,1.28),skin,.3,par=s.h,seg=6); s.body=box(col,(0,0,3),(2,1.05,2),shirt,.09,par=s.root); s.F={}
        me=bpy.data.meshes.new('fp'); me.from_pydata([(-.6,0,-.6),(.6,0,-.6),(.6,0,.6),(-.6,0,.6)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); [setattr(uv.data[i],'uv',u) for i,u in enumerate(((0,0),(1,0),(1,1),(0,1)))]
        for f in faces: o=obj('f_'+f,me.copy(),col,facemat(f),(0,-.655,.64),par=s.h); s.F[f]=o; o.visible_shadow=False
        s.arm=[]; s.leg=[]
        for k in (-1,1):
            a=empty(col,(k*1.5,0,3.75),s.root); box(col,(0,0,-.32),(.98,1.04,1.1),shirt,.09,par=a); box(col,(0,0,-1.22),(.94,1.0,1.0),skin,.12,par=a); s.arm.append(a); l=empty(col,(k*.5,0,2),s.root); box(col,(0,0,-1),(.98,1.04,2),pants,.09,par=l); s.leg.append(l)
    def face(s,n):
        for k,o in s.F.items(): o.hide_render=k!=n
def allof(o): return [o]+[x for c in o.children for x in allof(c)]
def show(o,v):
    for x in allof(o): x.hide_render=not v
