"""Re-open native master and standalone GLB independently."""
import bpy,sys,json,struct,math
from mathutils import Vector,Matrix
from pathlib import Path
root=Path(__file__).resolve().parent
if not bpy.app.background:
    raise RuntimeError('Use Blender in background mode (-b).')
build=root/'build'
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
master=root/'scene' if 'bundled' in args else build
print('Reading master',master.name,flush=True)
bpy.ops.wm.open_mainfile(filepath=str(master/'红岭中学-v0.15.blend'),load_ui=False,use_scripts=False)
sc=bpy.context.scene
assert sc.render.engine=='CYCLES' and sc.frame_start==1 and sc.frame_end==4
assert sc.frame_current==2 and sc.camera.name.startswith('A')
assert len([o for o in sc.objects if o.type=='CAMERA'])==24
arch=next(c for c in sc.collection.children if c.name.startswith('01 '))
origin=next(o for o in arch.all_objects if o.name.startswith('02F 梁'))
assert len(arch.all_objects)>100
peaks=[max((o.matrix_world@Vector(p)).z for o in c.all_objects for p in o.bound_box) for c in arch.children]
print('Boxue and Qiwu roof elevations',peaks[:2])
assert 1.6<peaks[1]-peaks[0]<3.25
print('Mesh count',len(arch.all_objects))
link=next(c for c in arch.children if c.name.startswith('03'))
assert len(link.children)==4
assert set(x.name[:3] for x in link.children)=={'03F','05F','08F','13F'}
assert len([o for o in link.all_objects if not o.name.startswith('廊侧横幅')])==6
assert not any('侧翼外廊' in o.name or '背立面与廊口' in o.name for o in arch.all_objects)
assert all(not c.hide_render for c in arch.children)
assert not any(o.hide_render for o in link.all_objects)
BX=52.8*.923
J=68.25
print('Ratio of shortened length', (J-BX)/(87.5-BX))
assert .49<(J-BX)/(87.5-BX)<.51
assert len(arch.children)==8
# Identify the key components in the native geometry, before the independent GLB import.
arena,stand=arch.children[3],arch.children[4]
assert '艺体中心' in arena.name and '观众席' in stand.name
assert len(arena.children)==5 and len(stand.children)==4
for co,tok,qty in [(arena,'菱形球场围网',8),(arena,'篮架与球员席',8),(arena,'场地面层与弧线',8),(arena,'悬挑底板',3),(arena,'隔片和螺栓',3),(arena,'石笼 · 分仓角码',1),(arena,'倾斜竖片',1),(stand,'双横杆',1),(stand,'观众席银色防护栏',2),(stand,'十三榀弧桁架',1),(stand,'陶砖覆面',1),(stand,'曲面线阵音箱',1)]:
    parts=[o for o in co.all_objects if tok in o.name]
    assert len(parts)==qty, (tok,len(parts),qty)
    assert all(o.type=='MESH' and len(o.data.polygons)>=6 for o in parts)
    print('PASS geometry',tok,len(parts),sum(len(o.data.polygons) for o in parts))
sheets=[x for x in arena.all_objects if '场地面层与弧线' in x.name]
assert sorted(round(o.matrix_world.translation.z,2) for o in sheets)==[5.87]*2+[8.59]*2+[11.31]*2+[14.03]*2
usedm={mt.name for ob in arch.all_objects for mt in ob.data.materials}
for metal in ('缎面不锈钢','砂光不锈钢','拉丝钢栏杆','亮银管','钢蓝灰锌片'):
    assert any(metal in s for s in usedm),metal
cams={o.name[:1]:o for o in sc.objects if o.type=='CAMERA'}
assert sorted(cams)==list('ABCDEFGHIJKLMNOPQRSTUVWX')
lens=json.loads((root/'lens15.json').read_text(encoding='utf8'))
for key,code in zip(['Steps','Seats','Stage','Curve','Roof','Mesh','Dusk','Wide','Loge'],'ABCDEFGHM'):
    cam=cams[code];d=lens[key];w,h=d['size'];f,cx,cy=d['lens']
    assert abs(cam.data.lens-36*f/w)<1e-4
    assert abs(cam.data.shift_x-(w*.5-cx)/w)<1e-5 and abs(cam.data.shift_y-(cy-.5*h)/w)<1e-5
    assert (cam.location-Vector(d['loc'])).length<.0001
    assert ((cam.matrix_world.to_3x3()@Vector((0,0,-1)))-Vector(d['orientation'][2])).length<1e-5
front=cams['W']
assert abs(front.data.lens-34.1)<1e-4 and abs(front.data.shift_y+.09)<1e-5
assert (front.location-Vector((64.07,124.335,11.45))).length<.0001
assert ((front.matrix_world.to_3x3()@Vector((0,0,-1)))-Vector((-71.57,0,-6.98)).normalized()).length<.0001
print('PASS 10 photo camera transforms and 24 native cameras')
assert len(arch.children[5].children)==4
for idx,dorm in enumerate(arch.children[5].children):
    assert dorm.name.startswith('ABCD'[idx])
    for token,expected in [('食堂外墙',1),('食堂外窗花池',1),('围护与红陶外框',2),('窗组与晾台',2),('后栋 · 白色',1),('外机与折边',2)]:
        assert sum(token in ob.name for ob in dorm.all_objects)==expected,(token,dorm.name)
    print('PASS',dorm.name,len(dorm.all_objects),'parts')
assert all(len(c.all_objects) for c in arch.children)
inv=(Matrix.Translation((-23,13.5,0))@Matrix.Rotation(math.radians(-18),4,'Z')).inverted()
qwall=next(o for o in arch.all_objects if '圆弧墙与暖灰横带' in o.name)
qverts=[inv@qwall.matrix_world@v.co for v in qwall.data.vertices]
def landing_contacts(verts,x,z):
    return [v for v in verts if abs(v.x-x)<.001 and abs(v.z-z)<.002 and 8.3<v.y<14.0]
for k,z in [(3,10.41),(4,16.45),(5,20.2),(8,30.04),(13,48.43)]:
    p=landing_contacts(qverts,J,z)
    assert len(p)>=2,(k,p)
    mid=20.90048284668182*(1-7.45/16.21)
    if k==5: assert min(v.y for v in p)>mid
    if k==4: assert max(v.y for v in p)<mid
    print(k,'Qiwu landing',round(min(v.y for v in p),2),round(max(v.y for v in p),2))
# Read floor level and deck footprint directly from the mesh geometry.
sx=.923
for k,base in [(3,10.08),(5,18.0),(8,29.71),(13,48.10)]:
    o=next(ob for ob in link.all_objects if ob.name.startswith(f'{k:02}F'))
    pts=[inv@o.matrix_world@v.co for v in o.data.vertices[:16]]
    assert abs(max(v.z for v in pts)-base-.33)<.0002
    assert abs(min(v.x for v in pts)-52.8*sx)<.0002
    assert abs(max(v.x for v in pts)-(J-6.22 if k==5 else J))<.0002
    assert max(v.co.z for v in o.data.vertices)<base+3.86
    bx=next(it for it in arch.all_objects if it.name.startswith(f'{k:02}F 梁'))
    entry=[inv@bx.matrix_world@v.co for v in bx.data.vertices]
    ends=landing_contacts(entry,BX+.046*sx,base+.33)
    assert len(ends)>=2, (k,ends)
    assert abs(min(v.y for v in ends)-min(v.y for v in pts))<.002
    assert abs(max(v.y for v in ends)-max(v.y for v in pts))<.002
    print(k, 'span',base+.33)
for label,z in [('上行',20.20),('下行',16.45)]:
    ob=next(o for o in link.all_objects if o.name.startswith(label))
    pts=[inv@ob.matrix_world@v.co for v in ob.data.vertices]
    assert min(abs(v.z-z) for v in pts if abs(v.x-J)<.001)<.0002
    print(label,'all-x',min(v.x for v in pts),'stringer',min(v.x for v in pts[:8]),'threshold',(J-6.22))
    # The contrasting tile is inlaid on the flat section, ahead of the first riser.
    assert abs(sum(v.x for v in pts[:4])/4-(J-6.22))<.0002
    assert abs(sum(v.x for v in pts[4:8])/4-(J-1.58))<.0002
    assert abs(sum(v.z for v in pts[:4])/4+.225-18.33)<.0002
    assert abs(sum(v.z for v in pts[4:8])/4+.225-z)<.0002
    print(label, z)
assert len([o for o in arch.all_objects if '背立面与窗台' in o.name])==18
assert not any(o.type!='MESH' for o in arch.all_objects)
assert not any(img.filepath for img in bpy.data.images if not img.packed_file)
assert not any(ft.filepath for ft in bpy.data.fonts if ft.name!='Bfont' and ft.packed_file is None)
assert not bpy.data.libraries
assert len([o for o in arch.all_objects if '开放平台' in o.name])==2
assert len([o for o in arch.all_objects if o.name.startswith('立体字')])==8
s=next(o for o in sc.objects if o.name=='西南日光')
for frame in (1,2,3,4):
    sc.frame_set(frame);bpy.context.view_layer.update()
    print('SUN',frame,s.data.energy)
    assert (s.data.energy>1)==(frame>=2)
print('External resources',bpy.utils.blend_paths(absolute=False,packed=False))

origin=next(o for o in arch.all_objects if '圆弧墙' in o.name)
# Verify the actual sequence and spacing of the mesh letters, including missing glyphs.
from collections import Counter
copy15=json.loads((root/'inscriptions.json').read_text(encoding='utf-8-sig'))
def glyphs(c,prefix):
    found=[o for o in c.all_objects if o.name.startswith(prefix+' ')]
    assert all(o.type=='MESH' and len(o.data.polygons)>0 for o in found)
    return found
def char(o):
    return o.name.split(' ')[-1].split('.')[0]
def check_line(items,text,coord):
    letters=sorted(items,key=coord)
    visible=[(i,k) for i,k in enumerate(text) if k.strip()]
    assert ''.join(char(o) for o in letters)==''.join(k for i,k in visible),([o.name for o in letters],text)
    if len(visible)>2:
        a=coord(letters[0])
        step=(coord(letters[-1])-a)/(visible[-1][0]-visible[0][0])
        assert step>.01 and all(abs(coord(ob)-a-(idx-visible[0][0])*step)<.001 for ob,(idx,_) in zip(letters,visible))
def pos(o):
    return o.matrix_world.translation
for group in link.children:
    code=group.name[:2]
    obs=glyphs(group,'廊侧横幅')
    for key in (['13-上','13-下'] if code=='13' else [code]):
        row=[o for o in obs if code!='13' or (pos(o).z>50)==key.endswith('上')]
        check_line(row,copy15['bridge'][key],lambda o:-pos(o).x)
banners=glyphs(stand,'看台横幅')
for flag,c in [('L',-1),('R',1)]:
    check_line([o for o in banners if (pos(o).y-124)*c>0],copy15['stand']['banner'+flag],lambda o:pos(o).y)
hang=glyphs(stand,'看台吊字')
for front in (False,True):
    check_line([o for o in hang if (pos(o).x>-16.47)==front and pos(o).y<124],copy15['stand']['left'],lambda o:pos(o).y)
    check_line([o for o in hang if (pos(o).x>-16.47)==front and pos(o).y>124],copy15['stand']['right'],lambda o:pos(o).y)
assert sum('条形信息屏 · 息屏' in o.name for o in stand.all_objects)==1
assert not glyphs(stand,'立面字')
assert not glyphs(arch.children[6],'立面字')
assert Counter(map(char,glyphs(arena,'立面字')))==Counter(copy15['gym']+''.join(copy15['courts']))
assert all('橙红LED' not in m and '烤漆红字' not in m for m in usedm)
print('PASS 5 bridge rows, 2 stand banners, raised signs, letter order, empty screen and blank spaces')
native={}
loc=origin.matrix_world.inverted()
for ob in arch.all_objects:
    if not ob.data.vertices:raise RuntimeError(ob.name)
    pts=[loc@ob.matrix_world@Vector(p) for p in ob.bound_box]
    native[ob.name]=[[min(v[i] for v in pts),max(v[i] for v in pts)] for i in range(3)]
import hashlib
badgeArt=(build/'emblem1.jpg').read_bytes()
signature=hashlib.sha256(badgeArt).hexdigest()
assert signature=='1c035eef75f944b72c0725b9eca85a8393cce14cd2bc6b51b2aed89c8bae9ec3'
badge=next(ob for ob in stand.all_objects if ob.name=='主席台 · 红岭中学校徽')
assert not any('原创圆形' in ob.name for ob in stand.all_objects)
def checkCrest(crestObj,blend=False):
    me=crestObj.data
    surface=me.materials[0].node_tree
    tex=next(n for n in surface.nodes if n.type=='TEX_IMAGE')
    assert tuple(tex.image.size)==(640,640)
    if blend:assert tex.image.packed_file and tex.image.packed_file.data==badgeArt
    assert me.uv_layers.active and len(me.polygons)==192
    assert next(i for i in surface.nodes if i.type=='BSDF_PRINCIPLED').inputs['Base Color'].is_linked
    if blend:
        for lp in me.loops:
            x,y,z=me.vertices[lp.vertex_index].co
            u,v=me.uv_layers.active.data[lp.index].uv
            assert abs(u-.5-.5*(x-.368)/1.137)<1.e-5 and abs(v-.5-.5*(z-5.756)/1.137)<1.e-5
checkCrest(badge,True)
artLogo=bpy.data.objects['艺体中心 · 红岭中学校徽']
checkCrest(artLogo)
assert artLogo.data.materials[0]==badge.data.materials[0]
assert len(artLogo.data.uv_layers.active.data)==len(badge.data.uv_layers.active.data)
assert all((u.uv-v.uv).length<1e-6 for u,v in zip(artLogo.data.uv_layers.active.data,badge.data.uv_layers.active.data))
print('PASS two mounts, same artwork, identical UV mapping')
print('PASS packed JPEG, UV, material. SHA256',signature)
print('PASS Blender master, lighting keys, 24 cameras, no linked photos, no external libraries')
src=(build/'红岭中学-v0.15.glb').read_bytes()
assert struct.unpack_from('<4sII',src)==(b'glTF',2,len(src))
n,typ=struct.unpack_from('<I4s',src,12)
assert typ==b'JSON'
o=json.loads(src[20:20+n])
assert len(o['materials'])>85
assert any('篮板' in m['name'] and m.get('alphaMode')=='BLEND' for m in o['materials'])
assert any('钢蓝灰锌片' in m['name'] for m in o['materials'])
assert len(o['meshes'])==len(native)
print('Mats',len(o['materials']),'Triangles',sum(o['accessors'][p['indices']]['count']//3 for mesh in o['meshes'] for p in mesh['primitives']))
assert all(x not in o for x in ('cameras','animations','skins'))
assert len(o['images'])==len(o['textures'])==1
crest=o['images'][0]
assert 'bufferView' in crest and 'uri' not in crest and crest['mimeType']=='image/jpeg'
loc=o['bufferViews'][crest['bufferView']]
imageOffset=20+n+8+loc.get('byteOffset',0)
encoded=src[imageOffset:imageOffset+loc['byteLength']]
print('GLB JPEG SHA256',hashlib.sha256(encoded).hexdigest())
assert encoded==badgeArt
crestPrimitives=next(m for m in o['meshes'] if m['name']=='主席台 · 红岭中学校徽')['primitives']
assert len(crestPrimitives)==1 and 'TEXCOORD_0' in crestPrimitives[0]['attributes']
pbr=o['materials'][crestPrimitives[0]['material']]['pbrMetallicRoughness']
assert pbr['baseColorTexture']['index']==0 and pbr.get('baseColorFactor',[1,1,1,1])==[1,1,1,1]
print('PASS embedded original crest in GLB and texture coordinates')
assert 'uri' not in o['buffers'][0]
assert not any('users' in str(d).lower() or 'codex' in str(d).lower() for d in o['nodes'])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(build/'红岭中学-v0.15.glb'))
bpy.context.view_layer.update()
checkCrest(bpy.context.scene.objects['主席台 · 红岭中学校徽'])
checkCrest(bpy.context.scene.objects['艺体中心 · 红岭中学校徽'])
assert set(native)=={ob.name for ob in bpy.context.scene.objects}
anchor=next(ob for ob in bpy.context.scene.objects if '圆弧墙' in ob.name)
loc=anchor.matrix_world.inverted()
max_delta=0.
for ob in bpy.context.scene.objects:
    pts=[loc@ob.matrix_world@Vector(p) for p in ob.bound_box]
    xyz=[[min(v[i] for v in pts),max(v[i] for v in pts)] for i in range(3)]
    delta=max(abs(x-y) for a,b in zip(xyz,native[ob.name]) for x,y in zip(a,b))
    max_delta=max(max_delta,delta)
    assert delta<.001,(ob.name,delta)
print('PASS independent import and relative AABB match for all',len(native),'architectural meshes. Max difference',max_delta,flush=True)
