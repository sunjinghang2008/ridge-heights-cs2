sc.name='红岭中学  /  操场周边  ·  01 暮色   02 日景'
ARCH.name='01  建筑与运动场  |  ARCHITECTURE'
ARENA=collection('04  艺体中心 · 石笼与白桁架',ARCH)
STAND=collection('05  观众席与主席台',ARCH)
HOUSES=collection('06  宿舍与食堂',ARCH)
SHOP=collection('07  林畔小卖部',ARCH)
SPORTS=collection('08  田径场',ARCH)
def pose(x,y,ang=0):return M.Translation((x,y,0))@M.Rotation(ang,4,'Z')
campus_turn=pose(-23,13.5,radians(-18))
bpy.context.view_layer.update()
for o in [*ARCH.all_objects,*[l for l in LIGHTS.objects if l.data.type!='SUN']]:
    o.matrix_world=campus_turn@o.matrix_world
bpy.context.view_layer.update()
def place(m,n,c,P=M.Identity(4)):
    o=m.make(n,c,False);o.matrix_world=P;return o
def light(P,p,watts,size,col='ffe0ac',d=0):
    a=P@V(p);lamp('檐下照明',a,watts,col,'AREA',size,(a.x,a.y,0),day=d)
def sign(text,p,sz,P,mt,c):
    global ox,oy
    ox=oy=0
    text_relief(text,[P@V((p[0]+(j-(len(text)-1)*.5)*sz,p[1],p[2])) for j in range(len(text))],sz,P.to_3x3()@M.Rotation(pi/2,3,'X'),mt,c,.014,.002,'立面字','simhei')
def seg(m,p,q,w,c):m.span(p,q,w,w,c)
def fence(m,x,y,z,t,high=1.16,step=.135,mt=rail):
    n=max(2,round(abs(x-t)/step))
    for i in range(n+1):
        u=x+(t-x)*i/n
        m.rect((u,y,z+high*.5),(.046 if i%8==0 else .023,.042,high),mt)
    for h in (.1,high):m.rect(((x+t)*.5,y,z+h),(abs(x-t),.067,.057),mt)
paint=solid('草坪标线','f7f1d7',.79)
ruby=solid('跑道 · 砖红颗粒','a34840',.83,stain=(.84,'7b302a'),bump=(90,.32,.023))
asphalt=solid('庭院灰砖','afaba0',.72,stain=(.3,'807f76'),bump=(66,.28,.019))
m=Mesh()
m.rect((42,103,-.178),(200,322,.26),asphalt)
m.rect((46,120,-.49),(392,380,.6),granite)
m.make('场外地面',FIELD,False)
m=Mesh()
m.rect((46,103,-.076),(184,294,.06),asphalt)
def track(r):
    return [(46+r*cos(a),yc+r*sin(a)) for yc,aa in [(172,0),(82,pi)] for a in [aa+i*pi/120 for i in range(121)]]
def ring(inr,outr,z,mt):
    a=track(inr);b=track(outr)
    for j in range(len(a)):m.patch([(x,y,z) for x,y in [a[j-1],b[j-1],b[j],a[j]]],mt)
ring(35.87,47.38,.003,ruby)
ring(47.38,47.62,.01,slit)
for j in range(9):ring(36+j*1.22-.023,36+j*1.22+.023,.012,line)
for j in range(8):
    for side0 in (-1,1):
        x=46+side0*(36.61+j*1.22)
        for y in (92,162):m.rect((x,y,.015),(1.21,.06,.009),line)
        for y in (95,122,148):
            m.patch([(x-.24,y,.015),(x+.24,y,.015),(x,y+.58*side0,.015)],line)
    a=(j+1)*.17
    seg(m,(46+(36+j*1.22)*cos(a),172+(36+j*1.22)*sin(a),.017),(46+(37.22+j*1.22)*cos(a),172+(37.22+j*1.22)*sin(a),.017),.051,line)
for i in range(30):
    def width(y):
        return sqrt(max(0,36**2-max(0,abs(y-127)-45)**2))
    for j in range(18):
        a=46+i*5.4+j*.3;b=a+.3
        fill14=ruby if a>=180.999 else turf[i%2]
        m.patch([(46-width(a),a,.006),(46+width(a),a,.006),(46+width(b),b,.006),(46-width(b),b,.006)],fill14)
def mark(ax,ay,bx,by,w=.098):m.span((ax,ay,.015),(bx,by,.015),w,.011,paint)
def arc(x,y,r,s,e):
    for j in range(64):
        a=s+(e-s)*j/64;b=a+(e-s)/64
        mark(x+r*cos(a),y+r*sin(a),x+r*cos(b),y+r*sin(b))
arc(46,127,9.15,0,tau);mark(13,127,79,127)
for d in [-1,1]:
    y=127+d*51
    mark(46+d*33,76,46+d*33,178);mark(13,y,79,y)
    for w,l in [(20.16,16.5),(9.16,5.5)]:
        mark(46-w,y-d*l,46+w,y-d*l)
        for s in [-1,1]:mark(46+w*s,y,46+w*s,y-d*l)
    arc(46,y-d*11,9.15,-d*.645,-d*(pi-.645))
    m.cyl((46,y-d*11,.009),(46,y-d*11,.018),.167,paint,24)
    for r in [0,1]:
        a=y+d*(2-r*.62)
        m.cyl((42.34,a,2.44*r),(49.66,a,2.44*r),.038,frame)
        for x in [42.34,49.66]:
            m.cyl((x,y,2.44*r),(x,a,2.44*r),.046,frame)
    for x in [42.34,49.66]:
        m.cyl((x,y,0),(x,y,2.44),.062,frame)
        m.cyl((x,y+2*d,0),(x,y+1.38*d,2.44),.034,frame)
        for j in range(1,17):
            m.cyl((x,y,j*.144),(x,y+(2-.62*j/17)*d,j*.144),.007,nets,5)
    m.cyl((42.34,y,2.44),(49.66,y,2.44),.062,frame)
    for j in range(49):
        x=42.34+7.32*j/48
        m.cyl((x,y+2*d,0),(x,y+1.38*d,2.44),.007,nets,5)
        m.cyl((x,y+1.38*d,2.44),(x,y,2.44),.007,nets,5)
    for j in range(1,17):
        a=y+(2-.62*j/17)*d;m.cyl((42.34,a,j*.144),(49.66,a,j*.144),.007,nets,5)
for x in [20.8,71.2]:
    m.rect((x,183.83,.026),(9.23,2.94,.043),warm)
    for t in [-1,1]:
        m.rect((x,183.83+t*1.46,.059),(9.41,.07,.043),line)
        m.rect((x+t*4.65,183.83,.059),(.081,3.02,.043),line)
place(m,'八道环形跑道 · 草坪 · 球门',SPORTS)
sun.rotation_euler=(V((0,0,0))-V((-46,-43,82))).to_track_quat('-Z','Y').to_euler()



for x,y in [(18,98),(20,172),(74,167),(75,90)]:
    lamp('远场泛光',(x,y,19),5610,'fff4e1','AREA',21,(x,y,0))
lamp('看台天光',(21,109,17),2840,'fff8ec','AREA',23,(-10,128,4),day=3520)
lamp('商店天光',(1,46,13),765,'ffdcb4','AREA',13,(-16,44,2),day=1890)
