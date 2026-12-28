# Independent elevation in local metre coordinates. Horizontal courses are facade features.
ox,oy,_=W(END,A,0);width=(END-Q)*SX;dep=(B-A)*SY
radius=1.32
def send(mesh,name,cc,bev=0):
    return mesh.make(name,cc,False,bev=bev,origin=(ox,oy,0))
white=solid('象牙白 · 细面马赛克','fff8e9',.56,stain=(1.12,'e8e2d7'),bump=(147,.1,.004))
band=solid('香槟灰 · 弧形横带','e5ddd0',.56,stain=(1.47,'cac1b7'),bump=(118,.125,.006))
joint=solid('细分格','b7afa3',.72)
bronze=solid('楼名 · 烟金拉丝铜','bc9156',.326,.59,emit=('edb379',.041,.052),coat=.19)
polish=solid('楼名 · 抛光倒角','eed19b',.21,.75)
darkgold=solid('楼名 · 古铜侧边','584128',.29,.74)
ivory=solid('外廊 · 象牙白金属','ededed',.365,.334)
cloth=solid('织物 · 暖朱红','c52c31',.7,bump=(65,.13,.009))
printgold=solid('织物 · 金黄','ffca70',.55,emit=('ffc763',.20,.06))
def corner(m,z,t,r,mat):
    # A tangent quarter-cylinder at the street corner, and a mirrored return at the far end.
    for v in [0,1]:
        X,Y=((-radius,radius) if not v else (-width+radius,radius))
        a=-pi/2 if not v else -pi
        start=len(m.v);n=32
        for j in range(n+1):
            th=a+pi*.5*j/n
            for h in [z,t]:m.v.append((X+r*cos(th),Y+r*sin(th),h))
            if j:
                i=start+j*2
                m.poly((i-2,i,i+1,i-1),mat,True)
        m.patch([(X,Y,t)]+m.v[start+1::2],mat)
        # Close both arcs with a lower cap
        m.patch([(X,Y,z)]+list(reversed(m.v[start:start+2*n+2:2])),mat)
def block(m,x1,x2,z,t,d,th,mt):
    box(m,x1,x2,d,d+th,z,t,mt)
def glazing(m,a,b,z,t,n,lit=False,d=.27):
    r=(b-a)/n
    for i in range(n):
        x=a+i*r
        block(m,x,x+r,z,t,d+.083,.041,rnd.choice(sheen[:5]) if lit else rnd.choice(glass+cold))
        block(m,x,x+.058,z,t,d,.123,sash2)
        block(m,x+.062,x+.077,z,t,d+.021,.085,ink)
        if (i+int(z))%3==1:
            block(m,x+.132,x+.179,z+.19,z+.35,d-.017,.061,rail)
    block(m,b-.042,b,z,t,d,.13,rails)
    for y in (z,t-.047):block(m,a,b,y,y+.047,d-.015,.152,sash2)
    block(m,a-.032,b+.032,z-.061,z-.014,d-.143,.296,drip)
def course(m,z,t,s,mt):
    corner(m,z,t,radius+s,mt)
    block(m,-width+radius,-radius,z,t,-s,.42+s,mt)
    box(m,-.42,s,radius,4.05,z,t,mt)
    box(m,-width-s,-width+.4,radius,2.21,z,t,mt)
def text_relief(chars,positions,size,rot,mat,co,thick=.035,edge=.012,label='楼名',style='simkai'):
    path=fontpath(style if '.' in style else style+'.ttf')
    font=bpy.data.fonts.load(str(path))
    for j,(ch,pos) in enumerate(zip(chars,positions)):
        if not ch.strip():continue
        cu=bpy.data.curves.new('笔画','FONT');cu.body=ch;cu.font=font;cu.fill_mode='BOTH'
        cu.align_x='CENTER';cu.align_y='CENTER';cu.size=size;cu.extrude=thick;cu.bevel_depth=edge;cu.bevel_resolution=2;cu.resolution_u=5
        for mtl in ([mat,darkgold,polish] if label=='楼名' else [mat]):cu.materials.append(mtl)
        ob=bpy.data.objects.new('字模',cu);co.objects.link(ob)
        ob.location=V((ox,oy,0))+V(pos);ob.rotation_euler=rot.to_euler()
        bpy.context.view_layer.update()
        me=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        if label=='楼名':
            for p in me.polygons:
                p.material_index=0 if p.normal.z>.98 else (1 if p.normal.z<.12 else 2)
        out=bpy.data.objects.new(label+' '+ch,me);out.matrix_world=ob.matrix_world.copy();co.objects.link(out)
        bpy.data.objects.remove(ob,do_unlink=True);bpy.data.curves.remove(cu)
    bpy.data.fonts.remove(font)
turn=M([[0,0,1],[1,0,0],[0,1,0]])
def facade():
    s=Mesh();w=Mesh();dec=Mesh()
    levels=[73.0-3.84*i for i in range(19)]+[.12]
    for j,z in enumerate(levels[:-1]):
        b=levels[j+1]
        thick=.91 if j!=0 else .87
        course(s,z-thick,z,.017,band)
        course(s,z-thick-.012,z-thick,.012,band)
        # light ribbon horizon, narrow isolated sash and return
        corner(s,b,z-thick,radius,white)
        box(s,-.37,0,radius,4.05,b,z-thick,white)
        box(s,-width,-width+.4,radius,2.17,b,z-thick,white)
        block(s,-4.21,-radius,b,z-thick,0,.39,white)
        block(s,-5.86,-4.21,b,z-2.662,0,.36,white)
        block(s,-5.86,-4.21,z-.966,z-thick,0,.41,white)
        glazing(w,-5.86,-4.21,z-2.662,z-.966,2,j in (3,5,8,12),.155)
        block(s,-12.84,-5.86,b,z-thick,0,.41,white)
        block(s,-width+radius,-12.84,b,b+.48,.0,.33,white)
        block(s,-width+radius,-12.84,z-1.17,z-thick,.0,.31,white)
        block(s,-width+radius,-12.84,b+.48,z-1.17,2.02,.24,deep)
        block(s,-width+radius,-12.79,b-.11,b+.055,.15,2.14,under)
        for i in range(4):
            a=-width+radius+i*4.56;u=a+4.56
            block(s,a,a+.63,b+.47,z-1.14,.0,1.97,white)
            block(s,u-.15,u,b+.47,z-1.14,.0,.51,white)
            if (i==0 or i==2):
                glazing(w,a+.64,u-.149,b+.485,z-1.17,4,(j+i)%6==0,.31)
                for k in range(2):
                    block(dec,a+.59,u-.104,z-1.535-k*.193,z-1.481-k*.193,-.152,.37,ivory)
                for x in [a+.68,u-.17]:block(dec,x,x+.021,z-1.749,z-1.22,-.083,.117,drip)
            else:
                glazing(w,a+.66,u-.141,b+.53,z-1.19,4,j%4==1,1.774)
                for k in range(21):
                    x=a+.682+k*.153
                    block(dec,x,x+.022,b+.475,b+1.331,.133,.024,rail)
                block(dec,a+.64,u-.142,b+1.308,b+1.36,.113,.059,ivory)
                if (j+i)%3==0:
                    for k in range(2):
                        block(dec,a+.79+k*.58,a+1.32+k*.58,b+.91,b+1.38,.105,.05,linen[(i+j+k)%6])
            if i==3:block(s,u,-12.79,b,z-thick,.0,.46,white)
        # Slim construction joints and return at one end
        for x in [-6.44,-9.7,-12.37]:
            block(dec,x,x+.007,b,z-thick,-.004,.005,joint)
        block(s,-width+radius,-radius,b,z,2.55,.23,deep)
    course(s,.0,.12,.14,granite)
    course(s,73.0,77.05,0,white)
    course(s,77.05,77.11,.047,drip)
    # Dark vent bands in the raised parapet
    block(dec,-width+1.82,-13.3,74.44,75.91,-.044,.068,ink)
    for i in range(9):block(dec,-width+1.78,-13.28,74.44+i*.158,74.472+i*.158,-.08,.072,rails)
    for i in range(6):
        x=-width+1.81+i*3.47
        block(dec,x,x+.17,74.33,76.06,-.133,.16,por)
    box(s,-width+1.14,-9.68,1.5,dep-.28,71.2,75.72,side)
    box(s,-width+1.14,-.42,.41,4.31,76.896,77.028,under)
    box(s,-width+radius,-.429,.32,4.21,77.026,77.071,side)
    box(s,-width+1.14,-.42,4.215,4.35,73.42,77.02,white)
    for xx in [-width+1.23,-9.7,-.46]:
        box(s,xx-.128,xx+.02,.42,4.29,73.42,77.02,white)
    box(s,-width+.09,-7.16,2.2,dep,71.21,73.56,white)
    box(s,-width+.05,-7.12,2.17,dep+.043,73.54,73.71,drip)
    for x in [-width+1.54,-width+.38]:
        box(s,x,x+.12,1.52,2.3,0,73.5,por)
    box(s,-width,-width+.34,1.38,2.27,.12,73.51,white)
    box(s,-width+.48,-width+.64,2.11,dep,.12,71.34,deep)
    box(s,-5.1,-4.73,4.22,dep,.11,71.45,por)
    # The floor edges of the link are flush with each recessed landing.
    for j in range(1,len(QH)):
        z,t=QH[j-1:j+1]; floor=z+.33
        if j not in (3,4,5,8,13):
            box(s,-4.8,-.41,4.09,4.49,z,t,reveal)
            continue
        x1,x2=(-4.15,-.38)
        if j==5:x1=-2.00
        if j==4:x2=-2.16
        box(s,-4.8,x1,4.05,4.49,z,t,por)
        if x2<-.42:box(s,x2,-.41,4.05,4.49,z,t,por)
        box(s,x1,x2,2.76,4.49,z,floor,por)
        box(s,x1,x2,2.76,4.489,floor-.042,floor+.001,flooring)
        head=min(floor+2.66,t-.24)
        box(s,x1,x2,2.76,4.49,head,t,por)
        box(s,x1,x2,4.482,4.506,head,head+.137,jade)
        box(s,x1,x2,4.502,4.523,head+.036,head+.062,brass)
        box(s,x1,x2,3.03,3.17,floor,head,deep)
        for x in (x1,x2-.067):
            box(s,x,x+.067,3.15,4.495,floor,head,bright)
        for n in range(2):
            x=x1+n*(x2-x1)/2
            box(w,x,x+(x2-x1)*.5,3.18,3.243,floor,head,sheen[2+j%4])
            box(w,x-.022,x+.022,3.24,3.29,floor,head,sash)
            box(w,(x1+x2)/2-.107+n*.184,(x1+x2)/2-.075+n*.184,3.28,3.34,floor+.87,floor+1.468,rail)
        box(w,x1,x2,3.241,3.314,head-.51,head-.463,sash)
        box(w,x1+.18,x2-.18,3.71,3.801,head-.036,head,down)
    # End return.
    # The free arris has a second, smaller radius.
    def roll(h,H,extra,mt):
        for j in range(16):
            t=j*pi/32;t1=t+pi/32; r=.417+extra
            a=-.417+r*cos(t),4.05+r*sin(t); b=-.417+r*cos(t1),4.05+r*sin(t1)
            s.patch([(*a,h),(*b,h),(*b,H),(*a,H)],mt)
    for i,z in enumerate(levels[:-1]):
        roll(levels[i+1],z-.91,0,white)
        roll(z-.91,z,.017,band)
    roll(73.0,77.05,0,white)
    box(s,-4.48,-.416,4.05,4.466,71.23,77.05,white)
    box(s,-5.0,-.43,1.32,4.38,76.93,77.032,por)
    box(s,-width-.23,.16,-.21,dep+.21,-.08,.081,granite)
    send(s,'栖梧阁 · 圆弧墙与暖灰横带',QWALL)
    send(w,'栖梧阁 · 单窗与内凹窗扇',QGLASS)
    send(dec,'栖梧阁 · 飘板、分缝与百叶',QTRIM)
    text_relief(words15['qiwu'],[(.091,1.943,z) for z in [43.48,39.30,35.15]],2.32,turn,bronze,QTOP,.044,.021)
reveal=solid("凹入面 · 青灰细砖","79818a",.86,stain=(3.04,"5b636a"))
soff=solid("背阴梁底 · 清水面","464442",.86,stain=(.5,"26252a"))
facade()
def gallery():
    s=Mesh();w=Mesh()
    # Recessed wall, with a small return between the screens.
    for j in range(len(QH)-1):
        z,t=QH[j:j+2]
        for k in range(2):
            y=4.62+4.9*k
            box(s,-4.73,-4.44,y,y+4.87,z+.16,t-.05,reveal if 3<j<14 else deep)
            box(w,-4.41,-4.35,y+1.36,y+3.33,z+.95,t-.79,glass[(j+2*k)%6])
            box(w,-4.33,-4.26,y+1.32,y+3.39,t-1.38,t-1.345,rail)
            box(w,-4.33,-4.26,y+2.3,y+2.36,z+.91,t-.77,rails)
            box(w,-4.34,-4.21,y+1.28,y+3.4,z+.868,z+.94,drip)

    send(s,'栖梧阁 · 内退侧墙',QWALL)
    send(w,'栖梧阁 · 侧面蓝玻与窗框',QGLASS)
gallery()
