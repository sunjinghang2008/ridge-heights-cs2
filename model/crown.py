# Trim pieces on the long flank give the silhouette depth in grazing light.
m=Mesh()
for x in (18.13,26.32,34.55,42.78,50.99):
    m.rect((x,-.117,36.51),(.386,.56,60.7),bright)
    m.rect((x-.027,-.421,36.48),(.145,.102,60.71),drip)
    for lev in (2,7,13,17):
        z=H[lev-1]
        m.rect((x,-.176,z+.05),(.625,.71,.51),por)
for x in (18.73,26.95,35.2,43.41,50.44):
    m.cyl((x,.053,6.35),(x,.053,66.66),.078,drip,10)
    for z in H[1:-1]:
        m.cyl((x,.053,z+.41),(x,.053,z+.5),.108,rail,10)
for x in [8.46,14.56,17.61]:
    m.rect((x,-.012,36.4),(.041,.069,60.41),side)
for z in (H[6],H[12],H[17]):
    m.rect((34.85,-.176,z-.134),(33.8,.57,.46),bright)
    m.rect((34.85,-.41,z+.11),(33.85,.23,.083),drip)
m.make('纵向挑板与金属收口',TRIM)
# A framed roof lantern standing above a double set-back.
m=Mesh();q=Mesh()
z=H[17];p=H[18]
m.rect((L/2,D/2,z-.03),(L+.16,D+.12,.53),under)
m.rect((L/2,D/2,z+.23),(L+.21,D+.14,.17),drip)
m.rect((L/2,D/2,z+.34),(L-.24,D-.23,.15),panel)
for f,span in (('S',L),('N',L),('E',D),('W',D)):
    F=extr(f,m)
    F(-.11,span+.11,z-.35,z+.48,-.184,.51,bright)
    F(-.17,span+.17,z+.476,z+.56,-.215,.57,drip)
    F(-.094,span+.094,p-1.34,p,-.119,.82,bright)
    F(-.16,span+.16,p-.076,p+.055,-.193,.948,drip)
    F(.05,span-.05,p-1.43,p-1.33,-.017,.49,side)
    if f in ('S','N'):
        for u in (0,7.65,10.72,14.95,17.27,25.8,34.1,42.26,50.34):
            F(u,u+.69,z+.26,p-.13,-.063,.87,por)
        F(.0,span,z+.35,z+2.46,.107,.45,por)
        F(.0,span,p-2.28,p-.75,.07,.54,por)
        for a,b in [(.64,7.7),(8.34,10.8),(11.4,15.04),(15.5,17.3),(18.,25.82),(26.45,34.14),(34.7,42.28),(42.94,50.44)]:
            if a>7 and b<17:
                if a>10:grate(q,f,a,b,z+2.42,p-2.28,.34,.18)
                else:wall(m,f,a,b,z+2.43,p-2.2,.04,.3)
            elif a<3 or a>16:
                guard(q,f,a,b,z+2.43,.4,False,1.04)
                sashbay(q,f,a,b,z+2.37,p-2.08,1.83,7,'void')
                F(a,b,z+2.25,z+2.44,.41,1.63,por)
        F(50.65,span,z+.24,p-.66,.04,.5,bright)
    else:
        F(0,2.83,z+.31,p-.12,-.05,.85,por)
        F(2.83,4.0,z+.31,p-4.28,.046,.51,por)
        grate(q,f,2.83,4.,p-4.28,p-2.04,.25,.17)
        F(2.8,4.1,p-2.05,p-.57,.076,.51,por)
        F(4.,6.05,z+.31,p-.86,-.08,.79,por)
        F(span-.68,span,z+.31,p-.88,-.08,.86,por)
        F(5.88,span-.57,z+.45,z+.81,.052,.38,por)
        guard(q,f,6.04,span-.621,z+.78,.191,False)
        F(6.03,span-.645,z+.823,p-1.3,1.94,.27,deep)
        grate(q,f,6.68,span-1.44,z+1.38,p-1.83,1.76,.32)
m.rect((L*.5,D*.5,p-.68),(L-.61,D-.57,.21),side)
m.rect((24.6,D*.5,z+2.61),(41.66,D-4.05,4.4),side)
for a in [8,18,31,42]:
    m.rect((a,8.2,p+.22),(3.64,3.75,.4),panel)
    m.rect((a,8.2,p+.47),(3.8,3.9,.139),drip)
m.make('顶层框景梁与机房冠部',TOP,bev=.034)
q.make('上层暗窗 · 防护栏',TOP)
# Vertical relief lettering. Convert to real geometry, so the .blend needs no system font.
def relief(text):
    fpath=fontpath('simkai.ttf')
    font=bpy.data.fonts.load(str(fpath))
    rotation=M([[0,0,-1],[-1,0,0],[0,1,0]])
    for i,ch in enumerate(text):
        l=14-i
        cu=bpy.data.curves.new('铜字轮廓 '+str(l),'FONT')
        cu.body=ch;cu.font=font;cu.fill_mode='BOTH';cu.align_x='CENTER';cu.align_y='CENTER'
        cu.resolution_u=4;cu.size=2.3;cu.extrude=.029;cu.bevel_depth=.015;cu.bevel_resolution=1
        o=bpy.data.objects.new('竖排字 '+ch,cu);TRIM.objects.link(o)
        o.location=W(-.065,1.777,(H[l-1]+H[l])*.5+.016);o.rotation_euler=(R@rotation).to_euler()
        cu.materials.append(char)
        bpy.context.view_layer.update()
        me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        out=bpy.data.objects.new('立体字  '+str(l)+'  '+ch,me);out.matrix_world=o.matrix_world.copy()
        TRIM.objects.link(out)
        bpy.data.objects.remove(o,do_unlink=True);bpy.data.curves.remove(cu)
    if font.users==0:bpy.data.fonts.remove(font)
relief(words15['motto'])
