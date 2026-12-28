# Assemble the tower assets on a common local stage.
BX=L*SX
BY=D*SY
middle=(D-ymid)*SY
J=68.25
tip=V((J+4.49,middle+2.08,0))
rotQ=Matrix.Rotation(pi*.5,4,'Z')
qpose=Matrix.Translation(tip)@rotQ@Matrix.Translation(-W(END,A,0))
bpy.context.view_layer.update()
# Reverse the elevation order so that the terrace side looks over the common court.
flip=M.Diagonal((1,-1,1,1))
for ob in BOX.all_objects:
    if ob.name.startswith('立体字'):
        ob.location.y=BY-ob.location.y
    else:
        ob.data.transform(flip);ob.data.flip_normals()
        ob.location.y=BY
for ob in LIGHTS.objects:
    ob.location.y=BY-ob.location.y
    rot=ob.rotation_euler.to_matrix()
    ob.rotation_euler=(flip.to_3x3()@rot@flip.to_3x3()).to_euler()
def place_qiwu():
    bpy.context.view_layer.update()
    for ob in QI.all_objects:ob.matrix_world=qpose@ob.matrix_world
    bpy.context.view_layer.update()
def turn_site():
    bpy.context.view_layer.update()
    mv=Matrix.Translation((91,BY,0))@Matrix.Rotation(pi,4,'Z')
    for ob in list(SITE.all_objects)+list(set(LIGHTS.objects)-mark_site):
        ob.matrix_world=mv@ob.matrix_world
    bpy.context.view_layer.update()



lamp('铜字侧向洗墙', (69.8,17.72,42),142,'ffd7a4','AREA',(2.8,4.2),(70.88,13.46,39.52))
lamp('庭院暖光', (60.4,22.5,4),539,'ffe3c3','AREA',(7.45,3.2),(58.1,12,.62))
lamp('庭院入口', (71.3,18.4,5.03),352,'ffd1a9','AREA',(4,3),(70.6,13.4,.9))
for xx,zz in [(67.14,20.18),(67.14,16.445)]:
    lamp('栖梧阁 · 分梯檐下灯',(xx,middle+(1.02 if zz>19 else -1.02),zz+2.144),85,'ffe8c8','AREA',(1.21,.98),(68.42,middle+(1.02 if zz>19 else -1.02),zz+.89),day=45)
