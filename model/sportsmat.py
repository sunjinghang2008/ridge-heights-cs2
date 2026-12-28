# Ridge arcade. Local X parallel to each elevation, local +Y receding from the track.
r15=random.Random(45172)
s15=pose(98.5,157.7,-pi*.5)
t15=pose(-4.82,124,pi*.5)
p15=pi*.5
H1=5.87;rise=2.72;pitch=30.
def wallH(x):
    return H1+rise*(x/30)
SPW=collection('01  石笼基座与曲墙',ARENA)
SPS=collection('02  三段露台梯',ARENA)
SPU=collection('03  屋顶钢架与种植盒',ARENA)
SPA=collection('04  篮球场与防护网',ARENA)
SPT=collection('05  扶手、花槽与导视',ARENA)
TLS=collection('01  清水坐阶与金属扶手',STAND)
TST=collection('02  主席台与前沿栏杆',STAND)
TRO=collection('03  弧形网架与板瓦',STAND)
TLSOUND=collection('04  灯光、屏幕与扬声器',STAND)
blue13=solid('钴蓝烤漆','204599',.39,.27)
orange=solid('明黄漆','ffb82b',.41,.18)
wire=solid('石笼 · 锌灰细丝','848589',.46,.58)
meshmetal=solid('灰白浸塑金属网','9aa0a8',.43,.31)
anchor15=solid('钢梁节点 · 天青灰','92999f',.34,.41)
rail15=solid('圆形扶手 · 缎面不锈钢','ced1cf',.29,.73,coat=.1)
post15=solid('护栏立杆 · 雾灰氟碳','c1c6c9',.44,.24,stain=(4,'889196'))
low15=solid('外梯 · 珍珠灰栏板','c1c3c8',.52,.19,stain=(1.87,'9fa0a4'),bump=(104,.13,.002))
beam15=solid('框架 · 冷白烤漆','f4f5f3',.35,.19,stain=(2,'d4d6d8'))
grey15=solid('防尘屏 · 铝灰色','a2a9b1',.47,.24,stain=(1.64,'838d98'))
terra15=solid('上层路面 · 灰褐石板','a6a5a4',.71,bump=(43,.36,.014),stain=(2.61,'898987'))
white15=solid('场地线','fafafa',.61)
clay15=solid('跑道 · 暗红胶粒','af554a',.81,bump=(98,.31,.019),stain=(2.27,'863535'))
screen15=solid('底层玻璃','42525a',.24,.39,coat=.42)
coal15=solid('器材座 · 黑锌','252931',.47,.25)
slat15=solid('金属百叶 · 枪灰','6c7379',.33,.41)
chalk15=solid('旧涂料 · 暖灰','d9d8d2',.67,bump=(33,.083,.01),stain=(2,'bdc0ba'))
net15=solid('篮网 · 米灰','f9f6ef',.71)
rim15=solid('篮圈 · 朱红','cd4419',.37,.27)
cool15=solid('球场 · 蓝灰橡胶','8c99aa',.66,bump=(81,.18,.004),stain=(.27,'79828e'))
floorblue=solid('球场 · 湖蓝','047bc5',.63,bump=(103,.11,.004),stain=(.31,'135d9b'))
floorgreen=solid('球场 · 柠檬黄','d6e172',.65,bump=(100,.12,.003),stain=(.3,'bcc44c'))
chairblue=solid('场边 · 蓝座椅','468dd4',.36,coat=.17)
roofgreens=swatches('种植屋面','929747 828345 949a66 739459 637f41 a5a149',rough=.9,stain=(.69,'4d5b2d'),bump=(45,.36,.069))
roofplant=swatches('植被碎叶','a2a548 616b35 6a7b36 a5ad73 8a9547 949959 666534',rough=.82)
courtlights=solid('场地照明 · 柔白','e1e4e9',.33,.14,emit=('e6f1ff',6,.17))
paleglass=solid('低铁玻璃 · 反射','98b7c1',.16,.43,coat=.61)
glassback=solid('篮板 · 透明钢化玻璃','b6cdd5',.09,.05,glass=.91,coat=.22)
gabions=swatches('石笼 · 褐灰片石','514942 433f3f 514b46 484244 4d4542 544941 463e3d',rough=.93,bump=(17,.36,.03),stain=(.75,'332c2a'))
for mt in gabions:
    # Three-dimensional cellular aggregate under the wire grid
    matg=mt.node_tree;mainbs=matg.nodes.get('Principled BSDF')
    tc=node(matg,'ShaderNodeTexCoord',(-1700,620))
    vo=node(matg,'ShaderNodeTexVoronoi',(-1450,670));vo.feature='DISTANCE_TO_EDGE';vo.inputs['Scale'].default_value=7.6
    link(matg,tc,'Object',vo,0)
    rr=node(matg,'ShaderNodeValToRGB',(-999,679))
    rr.color_ramp.elements[0].color=(.12,.09,.085,1);rr.color_ramp.elements[0].position=.009
    rr.color_ramp.elements[1].color=(1.57,1.56,1.6,1);rr.color_ramp.elements[1].position=.119
    link(matg,vo,'Distance',rr,0)
    mx=node(matg,'ShaderNodeMixRGB',(-240,520));mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.73
    matg.links.new(mainbs.inputs['Base Color'].links[0].from_socket,mx.inputs[1]);link(matg,rr,'Color',mx,2)
    link(matg,mx,0,mainbs,'Base Color')
    bu=node(matg,'ShaderNodeBump',(-131,-334));bu.inputs['Distance'].default_value=.021;bu.inputs['Strength'].default_value=.47
    link(matg,vo,'Distance',bu,'Height')
    matg.links.new(mainbs.inputs['Normal'].links[0].from_socket,bu.inputs['Normal'])
    link(matg,bu,'Normal',mainbs,'Normal')
rock=gabions
def cub(m,x0,x1,y0,y1,z0,z1,mt):
    if min(x1-x0,y1-y0,z1-z0)>.00005:m.rect(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),mt)
def tube(m,a,b,r,mt=rail15,detail=8): m.cyl(a,b,r,mt,detail)
def block4(m,A,B,C,D,mt):
    v=len(m.v);m.v.extend([A,B,C,D]);m.poly((v,v+1,v+2,v+3),mt)
def prism(m,a,b,d,h,mt):
    # Angled slab with upright end cuts, axis runs along its top.
    u=V(b)-V(a);q=V((-u.y,u.x,0)).normalized()*(d/2)
    pts=[V(a)-q,V(b)-q,V(b)+q,V(a)+q]
    m.patch(pts,mt)
    base=[p-V((0,0,h)) for p in pts];m.patch(base[::-1],mt)
    for j in range(4):m.patch([base[j-1],base[j],pts[j],pts[j-1]],mt)
def flatspan(m,a,b,w,d,mt):
    u=V(b)-V(a)
    if u.length<.0002:return
    q=(V((-u.y,u.x,0)).normalized() if abs(u.x)+abs(u.y)>.0001 else V((0,1,0)))
    m.rect((V(a)+V(b))*.5,(w,d,u.length),mt,M((q,u.normalized().cross(q),u.normalized())).transposed())
def divider(m,a,b,h=1.22,step=.121,spacing=1.50,base=post15,style=1):
    # Stainless round top rail with lower rail, bolted shoes and narrow vertical slats.
    a=V(a);b=V(b)
    if (b-a).length<.09:return
    d=V((0,0,1));N=max(1,round((b-a).length/spacing))
    tube(m,a+d*h,b+d*h,.035 if style else .028,rail15,10)
    for z in ([.101,h-.169] if style else [.119]):flatspan(m,a+d*z,b+d*z,.031,.031,base)
    for j in range(N+1):
        c=a.lerp(b,j/N)
        if style:
            m.rect(c+d*.018,(.119,.119,.041),base)
            tube(m,c+d*.036,c+d*.19,.048,base)
        tube(m,c,c+d*(h-.007),.026 if style else .017,base,8)
        if j!=N:
            K=max(2,round((b-a).length/N/step))
            for k in range(1,K):
                u=a.lerp(b,(j+k/K)/N)+d*((h-.14+.1)*.5 if style else (h+.119)*.5)
                m.rect(u,(.022,.022,h-.24 if style else h-.102),base)
def screenwire(m,a,b,h,sep=.103,r=.0036,mt=meshmetal,SLOPE=True):
    # Two diagonal wire families clipped exactly at the perimeter, no texture alpha.
    a=V(a);b=V(b);L=(b-a).length
    if min(L,h)<.05:return
    u=(b-a).normalized();v=V((0,0,1))
    for s in (1,-1):
        g=v if s==1 else -v;A=a if s==1 else a+v*h
        move=(u-g)*(.356*r)
        for j in range(-int(h/sep),int(L/sep)+1):
            t=j*sep
            p=A+u*max(0,t)+g*max(-t,0)
            q=A+u*min(L,t+h)+g*min(h,L-t)
            if (q-p).length>.003:m.patch([p-move,p+move,q+move,q-move],mt)
def ring_on(m,xc,yc,z,r,w,mt,n=60,t1=0,t2=tau):
    def p(i,k):
        a=t1+(t2-t1)*i/n;return (xc+cos(a)*k,yc+sin(a)*k,z)
    for i in range(n):m.patch([p(i,r-w),p(i,r),p(i+1,r),p(i+1,r-w)],mt)
def newpiece15(m,n,c,at):
    if m.f:place(m,n,c,at)
