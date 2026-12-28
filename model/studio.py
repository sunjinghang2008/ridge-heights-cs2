"""Hongling Middle School. Fictional exterior study in local coordinates."""
import bpy, sys, os, json, time, math, random
from math import sin,cos,tan,radians,pi,tau,sqrt,exp,atan2
from mathutils import Vector,Matrix,Euler,Quaternion
from pathlib import Path
ROOT=Path(__file__).resolve().parent
words15=json.loads((ROOT/'inscriptions.json').read_text(encoding='utf-8-sig'))
cfg=json.loads((ROOT/'lens02.json').read_text(encoding='utf8'))
arg=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
if not bpy.app.background:
    raise RuntimeError('Run in background mode (-b) to protect open scenes.')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.name="博学楼 × 栖梧阁  /  01 夜景   02 日景"
sc.unit_settings.system='METRIC'
sc.render.engine='CYCLES'
pr=bpy.context.preferences.addons['cycles'].preferences
try:
    pr.compute_device_type='OPTIX'
    pr.refresh_devices()
    for dev in pr.devices:dev.use=dev.type=='OPTIX'
    if any(dev.use for dev in pr.devices):sc.cycles.device='GPU'
except:pass
sc.render.threads_mode='AUTO'
sc.cycles.use_denoising=True
sc.cycles.denoiser='OPENIMAGEDENOISE'
sc.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL'
sc.cycles.denoising_use_gpu=False
sc.cycles.use_light_tree=True
sc.cycles.max_bounces=5
sc.cycles.diffuse_bounces=2
sc.cycles.glossy_bounces=2
sc.cycles.transparent_max_bounces=6
sc.cycles.transmission_bounces=3
sc.cycles.caustics_reflective=sc.cycles.caustics_refractive=False
sc.cycles.sample_clamp_indirect=3.2
sc.cycles.use_adaptive_sampling=True
sc.cycles.adaptive_threshold=.017
sc.cycles.seed=407
sc.cycles.samples=36
sc.render.use_persistent_data=True
sc.render.resolution_x=1280;sc.render.resolution_y=1706
sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGB'
sc.render.image_settings.compression=20
sc.render.use_stamp=False
sc.render.film_transparent=False
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.frame_start=1;sc.frame_end=2
sc.timeline_markers.new('蓝调暮色  ·  NIGHT',frame=1)
sc.timeline_markers.new('日照校色  ·  DAY',frame=2)
rnd=random.Random(200603)
V=Vector
M=Matrix
O=V((0,0,0))
R=M.Identity(3)
CAM=V(cfg['cam'])
CM=M([cfg['m'][0],cfg['m'][1],[-x for x in cfg['m'][2]]]).transposed()
SX=.923; SY=cfg['depth']/16.21
def W(x,y,z):return O+R@V((x*SX,y*SY,z))
def ray(u,v):return CM@V(((u-cfg['cx'])/cfg['f'],(cfg['cy']-v)/cfg['f'],-1))
def plane(u,v,z=0):
    d=ray(u,v);return CAM+d*((z-CAM.z)/d.z)
def yplane(u,v,y):
    d=ray(u,v);return CAM+d*(y/d.y)
def collection(name,parent=None):
    col=bpy.data.collections.new(name)
    (parent or sc.collection).children.link(col)
    return col
ARCH=collection('01  双楼与连廊  |  ARCHITECTURE')
BOX=collection("01  博学楼",ARCH)
QI=collection("02  栖梧阁",ARCH)
LINK=collection("03  四道露天连廊",ARCH)
FRAME=collection('01  横梁 · 角柱 · 陶板',BOX)
CURTAIN=collection('02  蓝玻 · 窗扇 · 百叶',BOX)
RECESS=collection('03  退台 · 栏杆 · 格栅',BOX)
BASE=collection('04  架空 · 圆柱 · 门厅外皮',BOX)
TOP=collection('05  屋顶 · 冠梁',BOX)
TRIM=collection('06  雨水管 · 压顶 · 遮阳',BOX)
LIGHTS=collection('02  光源  |  LIGHT')
RIG=collection('03  镜头  |  CAMERAS')
SITE=collection('04  取景衬景  |  CONTEXT')
FIELD=collection('01  场地 · 远景球门',SITE)
ROOF=collection('02  看台 · 弧桁架',SITE)
GREEN=collection('03  灌木与场边树木',SITE)
HILL=collection('04  远山 · 林冠',SITE)
def col(hexcode):
    if not isinstance(hexcode,str):return tuple(hexcode)
    a=hexcode.strip('#')
    def f(t):
        x=int(t,16)/255.
        return x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4
    return (f(a[:2]),f(a[2:4]),f(a[4:6]),1)
def tween(ob,attr,one,two):
    for fr,val in ((1,one),(2,two)):
        setattr(ob,attr,val)
        ob.keyframe_insert(data_path=attr,frame=fr)
def node(nt,typ,loc=(0,0),label=None):
    n=nt.nodes.new(typ);n.location=loc
    if label:n.label=label
    return n
def link(nt,a,i,b,j):nt.links.new(a.outputs[i],b.inputs[j])
def solid(label,C,rough=.56,metal=0,emit=None,bump=None,stain=None,glass=0,coat=0):
    mat=bpy.data.materials.new(label);mat.diffuse_color=col(C)
    mat.use_nodes=True
    mat.roughness=rough;mat.metallic=metal
    nt=mat.node_tree
    sh=nt.nodes.get('Principled BSDF')
    sh.location=(90,230)
    nt.nodes.get('Material Output').location=(440,230)
    sh.inputs['Base Color'].default_value=col(C)
    sh.inputs['Roughness'].default_value=rough
    sh.inputs['Metallic'].default_value=metal
    sh.inputs['Transmission Weight'].default_value=glass
    sh.inputs['Coat Weight'].default_value=coat
    sh.inputs['Coat Roughness'].default_value=.14
    if emit:
        sh.inputs['Emission Color'].default_value=col(emit[0])
        tween(sh.inputs['Emission Strength'],'default_value',emit[1],emit[2])
    if bump or stain:
        coord=node(nt,'ShaderNodeTexCoord',(-1110,-50))
        def noise(scale,detail,y):
            n=node(nt,'ShaderNodeTexNoise',(-800,y))
            n.inputs['Scale'].default_value=scale
            n.inputs['Detail'].default_value=detail;n.inputs['Roughness'].default_value=.66
            link(nt,coord,'Object',n,'Vector')
            return n
        if stain:
            scale,shadow=stain
            n=noise(scale,4,245)
            a=node(nt,'ShaderNodeValToRGB',(-470,245))
            a.color_ramp.elements[0].color=col(shadow);a.color_ramp.elements[0].position=.16
            a.color_ramp.elements[1].color=col(C);a.color_ramp.elements[1].position=.84
            link(nt,n,'Fac',a,'Fac');link(nt,a,'Color',sh,'Base Color')
        if bump:
            n=noise(bump[0],3,-110)
            a=node(nt,'ShaderNodeBump',(-420,-105))
            a.inputs['Strength'].default_value=bump[1]
            a.inputs['Distance'].default_value=bump[2]
            link(nt,n,'Fac',a,'Height');link(nt,a,'Normal',sh,'Normal')
    return mat
def swatches(prefix,palette,**kw):
    return [solid(prefix+f' · {i+1}',c,**kw) for i,c in enumerate(palette.split())]
def params(a):return tuple(a) if isinstance(a,(tuple,list,Vector)) else (a,a,a)
class Mesh:
    def __init__(self):
        self.v=[];self.f=[];self.mid=[];self.ms={};self.sm=[];self.circular=[]
    def poly(self,indices,m,smooth=False):
        if m not in self.ms:self.ms[m]=len(self.ms)
        self.mid.append(self.ms[m])
        if smooth:self.sm.append(len(self.f))
        self.f.append(indices)
    def patch(self,points,m,smooth=False):
        i=len(self.v);self.v.extend(points);self.poly(tuple(range(i,i+len(points))),m,smooth)
    def rect(self,cen,size,m,basis=None):
        i=len(self.v);dx,dy,dz=[v*.5 for v in size];x,y,z=cen
        if not min(size)>0:raise ValueError(size)
        corners=((-dx,-dy,-dz),(dx,-dy,-dz),(dx,dy,-dz),(-dx,dy,-dz),(-dx,-dy,dz),(dx,-dy,dz),(dx,dy,dz),(-dx,dy,dz))
        if basis is None:self.v.extend((x+a,y+b,z+c) for a,b,c in corners)
        else:self.v.extend(tuple(V(cen)+basis@V(v)) for v in corners)
        for a,b,c,d in ((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):
            self.poly((i+a,i+b,i+c,i+d),m)
    def span(self,p,q,w,d,m):
        p=V(p);q=V(q)
        self.rect((p+q)/2,(w,d,(q-p).length),m,(q-p).to_track_quat('Z','Y').to_matrix())
    def cyl(self,p,q,r,m,n=12,rt=None):
        a=V(p);b=V(q);axis=(b-a)
        if axis.length<1e-6:return
        axis.normalize()
        if abs(axis.z)>.99999 and r>.117:self.circular.append((len(self.v),2*n,a.x,a.y))
        u=axis.orthogonal().normalized();v=axis.cross(u);i=len(self.v)
        if rt is None:rt=r
        for orig,R0 in ((a,r),(b,rt)):
            self.v.extend(tuple(orig+(u*cos(tau*j/n)+v*sin(tau*j/n))*R0) for j in range(n))
        self.poly(tuple(range(i+n-1,i-1,-1)),m)
        self.poly(tuple(range(i+n,i+n*2)),m)
        for j in range(n):
            k=(j+1)%n;self.poly((i+j,i+k,i+k+n,i+j+n),m,True)
    def ell(self,p,r,m,n=14,k=8,noise=0):
        p=V(p);u,v,w=params(r)
        i=len(self.v);self.v.append(tuple(p-V((0,0,w))))
        for a in range(1,k):
            phi=pi*(a/k-.5)
            for b in range(n):
                t=tau*(b/n+.5*(a%2)/n)
                j=1+rnd.uniform(-noise,noise) if noise else 1
                self.v.append((p.x+cos(phi)*cos(t)*j*u,p.y+cos(phi)*sin(t)*j*v,p.z+sin(phi)*j*w))
        top=len(self.v);self.v.append(tuple(p+V((0,0,w))))
        for b in range(n):
            j=i+1+b;l=i+1+(b+1)%n
            self.poly((i,l,j),m,True)
            for a in range(k-2):
                self.poly((j,l,l+n,j+n),m,True);j+=n;l+=n
            self.poly((j,l,top),m,True)
    def make(self,name,co,local=True,bev=0,origin=None):
        if not self.f:return
        me=bpy.data.meshes.new(name)
        if local:
            self.v=[(a*SX,b*SY,c) for a,b,c in self.v]
            for start,n,dx,dy in self.circular:
                for k in range(start,start+n):
                    a,b,c=self.v[k];self.v[k]=((a/SX-dx)+dx*SX,(b/SY-dy)+dy*SY,c)
        me.from_pydata(self.v,[],self.f)
        for mat in self.ms:me.materials.append(mat)
        me.polygons.foreach_set('material_index',self.mid)
        for i in self.sm:me.polygons[i].use_smooth=True
        me.update()
        ob=bpy.data.objects.new(name,me)
        co.objects.link(ob)
        if local:ob.location=O;ob.rotation_euler=R.to_euler()
        if origin is not None:ob.location=origin
        if bev:
            be=ob.modifiers.new('边角  ·  Ease','BEVEL');be.width=bev;be.segments=2;be.limit_method='ANGLE';be.angle_limit=.72;be.harden_normals=True
        return ob
def lamp(name,pos,power,color,kind='POINT',size=1,target=None,spread=None,day=0):
    data=bpy.data.lights.new(name,kind);ob=bpy.data.objects.new(name,data);LIGHTS.objects.link(ob)
    ob.location=V(pos);data.color=col(color)[:3]
    if target is not None:ob.rotation_euler=(V(target)-V(pos)).to_track_quat('-Z','Y').to_euler()
    if kind=='AREA':
        if isinstance(size,tuple):data.shape='RECTANGLE';data.size=size[0];data.size_y=size[1]
        else:data.shape='DISK';data.size=size
        if spread:data.spread=radians(spread)
    elif kind=='SUN':data.angle=radians(size)
    else:
        data.shadow_soft_size=size
        if kind=='SPOT':data.spot_size=radians(spread or 65);data.spot_blend=.74
    tween(data,'energy',power,day)
    return ob
def camera(name,loc,focus=None,lens=45,aspect=1,shift=0):
    data=bpy.data.cameras.new(name)
    obj=bpy.data.objects.new(name,data);RIG.objects.link(obj)
    data.sensor_fit='HORIZONTAL'
    data.lens=lens;data.sensor_width=36;data.clip_start=.075;data.clip_end=1500;data.shift_y=shift
    data.passepartout_alpha=1
    obj.location=loc;obj.rotation_euler=(V(focus)-V(loc)).to_track_quat('-Z','Y').to_euler() if focus else CM.to_euler()
    return obj

Q=73.6; END=108.8; A=-1.8; B=A+14.48/SY
QH=[0,6.18,10.08,16.12,19.87,23.15,26.43]
bridged=(3,5,8,13)
ymid=7.45; ylo=ymid-2.08/SY; yhi=ymid+2.08/SY
def opening(k):
    return (ylo,yhi) if k==5 else (ylo+.056,yhi-.056)
