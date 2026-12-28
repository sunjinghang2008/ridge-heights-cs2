# Keep authored collection names and four complete lighting states in the native master.
import re
for ob in list(ARCH.all_objects):
    if ob.name.startswith('立面字') and not ob.data.vertices:
        bpy.data.objects.remove(ob,do_unlink=True)
sc.name='红岭中学  ·  艺体中心与看台 v0.15'
sc.camera=hero;sc.frame_set(2);sc.render.filepath='//Arena_'
sc.render.resolution_percentage=100;sc.render.resolution_x=2880;sc.render.resolution_y=1620;sc.cycles.samples=48
sc.cycles.adaptive_threshold=.012
sc.render.use_persistent_data=False
sc.render.threads_mode='AUTO'
sc.render.use_stamp=False
sc['版本']='红岭中学  /  艺体中心与看台  v0.15'
sc['范围']='虚构校园外观预览。视角和配色按照片估计，未作尺寸测绘。'
guide=bpy.data.texts.new('读我 · 艺体中心与看台')
guide.write('''红岭中学   /   艺体中心、观众席与主席台   v0.15

虚构校园的建筑外观预览。取景和部分颜色参考公开照片，体量与间距经过创作调整。场景未做测绘，没有完整室内或游戏逻辑。没有将实拍照片贴到建筑上。

打开时为 A 相机，按 F12 可渲染默认画面。更换相机后，可按下方清单设置分辨率与时间帧。第 1 帧为夜景，第 2 帧为日景，第 3 帧为看台柔光，第 4 帧为落日。用小键盘 0 在相机和普通视图间切换。

集合 01 下的 04 是艺体中心，05 是观众席和主席台。选择 04 下的 03、04、05 能单独看白钢架、球场护网和扶手。选择 05 下的 01、02、03 分别检查坐阶、台前栏杆和弧形桁架。集合 04 是渲染用的树木、山林和原创天际线。

通用模型 GLB 仅包含建筑和场地及日间基础材质，保留所有建筑构件的相对位置。细部光泽、发光、树木和天空请看本文件的渲染图。

公开参考
谷德设计网《红岭高中新艺体中心，深圳 / 源计划建筑师事务所》　摄影 吴嗣铭、张超
https://www.gooood.cn/new-sports-and-arts-centre-of-hongling-high-school-by-o-office-architects.htm
南都N视频《你的老师是“武林”高手？红岭教育集团师生惊艳校运会》　摄影 刘嘉琳，凤凰网刊载
https://feng.ifeng.com/c/8xduwpTSQNa
另参考用户提供的夜景照片、建筑外观描述及前版保存的外观研究。校徽上方为无字的深色信息屏。横幅只保留能核对的文字，遮挡和画外的部分留空。远景为虚构设计。
主席台采用红岭教育集团校徽原图，已打包入工程。选择 U 相机，设为第 3 帧和 2304 × 1536 画幅，可看校徽特写。
V 相机为艺体中心校徽近景。红字左侧的小圆标在实拍中不够清晰，这里按主席台校徽处理。石墙红字和小卖部招牌未能逐字辨认，保留空白。
图案核对　红岭中学官网
https://hlzx.szftedu.cn/images/hlzx2023_logo_pc.png
校徽图源　中考志愿网
https://zkzy-prod.oss-cn-shenzhen.aliyuncs.com/school/logo/71870a371ca3d08f91d945ea15693dd1.jpg

W 相机显示看台正面，X 相机显示双层横幅。横幅仅保留可辨的文字，缺字留空。字形为相近的系统字体。
看台吊字和两侧横幅　红岭中学高中部官网的运动会正面照
https://hlzx.szftedu.cn/gzb_9121/xx_9122/xyxw_9128/202511/W020251104384395901888.jpg
栖梧阁与连廊　福田教育《红岭中学食宿大揭秘》
https://freewechat.com/a/MzU5NTIyNDgzNg%3D%3D/2247743941/1

博学楼校训　深圳新闻网
https://www.sznews.com/news/content/mb/2020-12/24/content_23836189.htm
宿舍楼名　深圳新闻网
https://www.sznews.com/news/content/2020-08/12/content_23444972.htm

相机清单
''')
for k,(cam,fr,n,w,h) in shots.items():
    guide.write(f'{cam.name}　　{w} × {h}　　第 {fr} 帧　　{n}.png\\n'.replace('\\n','\n'))
    cam['渲染画幅']=f'{w} × {h}'
    if cam==dayView:cam['光照帧']='3 或 1'
    elif cam==dayWall:cam['光照帧']='2 或 1'
    else:cam['光照帧']=str(fr)
for inactive in bpy.data.objects:inactive.select_set(False)
bpy.context.view_layer.objects.active=None
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            sp=area.spaces.active
            sp.clip_end=1600;sp.clip_start=.075;sp.lens=50.
            sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
            sp.shading.light='STUDIO';sp.shading.show_cavity=True
            sp.shading.cavity_type='WORLD'
            sp.shading.show_specular_highlight=True
            sp.overlay.show_overlays=False
            sp.region_3d.view_distance=93
            sp.region_3d.view_location=V((102,128,8))
            sp.region_3d.view_rotation=hero.rotation_euler.to_quaternion()
            sp.region_3d.view_perspective='CAMERA'
            sp.region_3d.view_camera_zoom=-3
        elif area.type=='OUTLINER':
            try:area.spaces.active.show_restrict_column_render=True
            except:pass
for ob in HILL.objects:
    ob.display_type='SOLID'
bpy.context.preferences.filepaths.save_version=0
for f in bpy.data.fonts:
    if f.name!='Bfont' and f.filepath and f.filepath!='<builtin>':bpy.data.fonts.remove(f,do_unlink=True)
assert all(o.type=='MESH' for o in ARCH.all_objects)
assert not [img for img in bpy.data.images if img.filepath and not img.packed_file]
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'红岭中学-v0.15.blend'),compress=True)
print('Master saved',len(ARCH.all_objects),'architectural meshes.',flush=True)
# Turn a separate in-memory copy of the exterior into a self-contained GLB at the origin.
# Standard PBR approximations are used for procedural shaders, independent of render lighting.
center=V((46,127,0))
transform=Matrix.Translation(-center)@R.to_4x4().inverted()@Matrix.Translation(-O)
materials=set()
for ob in list(ARCH.all_objects):
    ob.select_set(True)
    ob.matrix_world=transform@ob.matrix_world
    for mat in list(ob.data.materials):materials.add(mat)
for mat in materials:
    if mat==badgeMat:continue
    # Flatten the authoring graphs to base color / metal / roughness. No extensions required.
    color=tuple(mat.diffuse_color);metallic=mat.metallic;rough=mat.roughness
    graph=mat.node_tree
    graph.animation_data_clear()
    for nod in list(graph.nodes):
        if nod.bl_idname not in ('ShaderNodeBsdfPrincipled','ShaderNodeOutputMaterial'):graph.nodes.remove(nod)
    sh=next(n for n in graph.nodes if n.bl_idname=='ShaderNodeBsdfPrincipled')
    sh.inputs['Base Color'].default_value=color
    sh.inputs['Metallic'].default_value=metallic
    sh.inputs['Roughness'].default_value=rough
    sh.inputs['Transmission Weight'].default_value=0.
    sh.inputs['Coat Weight'].default_value=0.
    sh.inputs['Emission Color'].default_value=(0,0,0,1)
    sh.inputs['Emission Strength'].default_value=0
    if mat==glassback:
        sh.inputs['Alpha'].default_value=.274
        mat.surface_render_method='BLENDED'
    mat.use_backface_culling=False
print('Portable materials',len(materials),flush=True)
bpy.context.view_layer.update()
bpy.ops.export_scene.gltf(filepath=str(OUT/'红岭中学-v0.15.glb'),export_format='GLB',use_selection=True,export_yup=True,export_lights=False,export_cameras=False,export_apply=False,export_animations=False,export_skins=False,export_morph=False,export_texcoords=True,export_normals=True,export_materials='EXPORT',export_extras=False,export_image_format='AUTO')
print('Portable exterior saved',flush=True)
