from math import copysign
# Hongling: courtyard elevation in four independent sets. Local frontage faces -Y.
ref14=json.loads((ROOT/'lens14.json').read_text(encoding='utf8'))
spacing,radius,hinge=ref14['form']
rh14=random.Random(7118)
def palette14(s):
    return [solid('宿舍 · '+t,c,.62,stain=(2.15,shadow),bump=(49,.09,.007)) for t,c,shadow in s]
red01,red02,ceramic,grey14,ivory14,plinth14,bal14,soffit14,roof14,gran14,stone14=palette14([
('红陶面砖','a04f47','773335'),('赤土面砖','b2584c','863c38'),('枣红小瓷砖','802f31','572628'),
('灰米釉砖','afaea7','81817e'),('米白小砖','f6f6f2','c9cdcc'),('花池压边','88443e','632c2a'),
('灰白阳台挑板','dfdfdc','b0b0ad'),('梁下浅灰','c5c5c1','a6a39e'),('银灰防水层','b3b2aa','8b8e92'),
('麻灰墙裙','8e8a80','66696b'),('浅灰场地看台','b7b3ac','989a96')])
def joints(mat,size,gap):
    g=mat.node_tree;bs=g.nodes.get('Principled BSDF')
    old=bs.inputs['Base Color'].links[0].from_socket
    co=node(g,'ShaderNodeTexCoord',(-1390,610))
    sep=node(g,'ShaderNodeSeparateXYZ',(-1180,610));link(g,co,'Object',sep,0)
    vec=node(g,'ShaderNodeCombineXYZ',(-952,622));link(g,sep,0,vec,0);link(g,sep,2,vec,1);link(g,sep,1,vec,2)
    br=node(g,'ShaderNodeTexBrick',(-681,665));br.offset=0
    link(g,vec,0,br,0)
    br.inputs['Color1'].default_value=(.81,.81,.81,1);br.inputs['Color2'].default_value=(1.06,1.06,1.06,1)
    br.inputs['Mortar'].default_value=(.49,.52,.54,1)
    br.inputs['Mortar Size'].default_value=gap;br.inputs['Mortar Smooth'].default_value=.75
    br.inputs['Brick Width'].default_value=size[0];br.inputs['Row Height'].default_value=size[1];br.inputs['Scale'].default_value=1.
    mx=node(g,'ShaderNodeMixRGB',(-227,468));mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.88
    g.links.new(old,mx.inputs[1]);link(g,br,'Color',mx,2);link(g,mx,0,bs,'Base Color')
    bu=node(g,'ShaderNodeBump',(-230,-405));bu.inputs['Distance'].default_value=.002;bu.inputs['Strength'].default_value=.17
    g.links.new(bs.inputs['Normal'].links[0].from_socket,bu.inputs['Normal'])
    link(g,br,'Color',bu,'Height');link(g,bu,0,bs,'Normal')
for mt in [red01,red02,grey14]:joints(mt,(.227,.084),.0026)
joints(ceramic,(.123,.062),.0022)
mull14=solid('食堂 · 海军蓝铝框','495968',.31,.38)
trim14=solid('食堂 · 窗格分隔','536060',.34,.45)
lam14=solid('食堂 · 横向铝百叶','93958d',.36,.51)
steel14=solid('阳台 · 砂光不锈钢','c2c5c6',.303,.58)
bronze14=solid('标识 · 黄铜','97743f',.32,.66,emit=('e8b666',.59,.05))
shade14=solid('枣红冲孔折边','793435',.43,.29,stain=(4,'5d2226'))
water14=solid('明装落水管','a74035',.44,.18)
air14=solid('外机 · 粉末涂层','e3dfca',.53,.14,stain=(2.2,'bdb9a5'))
grill14=solid('外机 · 风口','535950',.47,.38)
glass14=swatches('阳台 · 反光玻璃','4c5a60 55666c 2f444f 354654 465153 3d575f 617278',rough=.19,metal=.32,coat=.37)
obsc14=swatches('食堂 · 半透下窗','98b5bf b0c4cb a8c2cb 99b6be b3ccd6',rough=.39,metal=.13,coat=.22)
awning=solid('食堂 · 向天反光','c9d6e5',.14,.22,emit=('c8dfef',.28,.184),coat=.47)
off14=swatches('阳台 · 帘后','232522 1c221f 29302a 262a2a',rough=.72)
on14=[solid('暖光 · '+str(n),c,.24,.16,emit=(t,p,.065),coat=.31) for n,(c,t,p) in enumerate([('54605b','fff3c7',2.24),('526468','e3f5ff',1.45),('506069','f4deba',.66),('5e6262','ffe8c3',1.87)])]
dine14=[solid('餐厅 · 窗内光影 '+str(j),c,.27,.18,emit=(g,d,.063),coat=.31) for j,(c,g,d) in enumerate([('748785','ffeecc',1.43),('647775','f5fbff',1.28),('485a5c','d8ece6',.85),('6d7979','fff8cf',1.76)])]
clothes14=swatches('织物 · 晾晒','b9c8d0 465061 e6dfcf 77868b d8baae 3e5876 5f7b83 f7f2e3 46424a 364054',rough=.85)
bot14=swatches('窄叶花池','466335 31532e 58823e 718838 5c7837',rough=.72)
road14=solid('食堂外 · 沥青','535356',.85,bump=(99,.21,.025),stain=(3.3,'3b3d42'))
R14=M.Rotation
def rect14(m,x1,x2,y1,y2,z1,z2,mt):
    m.rect(((x1+x2)*.5,(y1+y2)*.5,(z1+z2)*.5),(x2-x1,y2-y1,z2-z1),mt)
def rod14(m,a,b,r,mat=steel14):m.cyl(a,b,r,mat,8)
def bar14(m,a,b,w,d,mat):
    m.span(a,b,w,d,mat)
def zoom14(m,a,b,y,z,h=1.07,sp=.136,mt=steel14):
    count=max(2,int(abs(b-a)/sp))
    for q in range(count+1):
        x=a+(b-a)*q/count
        m.rect((x,y,z+h*.5),(.039 if q%7==0 else .022,.032,h),mt)
    for dh,w in [(.07,.036),(h-.108,.026),(h,.052)]:m.rect(((a+b)/2,y,z+dh),(abs(b-a)+.018,.058,w),mt)
def railingSide(m,x,y1,y2,z,h=1.07):
    for j in range(1,max(2,int((y2-y1)/.136))+1):
        m.rect((x,y1+(y2-y1)*j/max(2,int((y2-y1)/.136)),z+h*.5),(.034,.023,h),steel14)
    for dz in [.075,h-.11,h]:m.rect((x,(y1+y2)/2,z+dz),(.053,y2-y1,.042),steel14)
def letters14(s,p,gap,size,P,dest,mat=bronze14,style='simkai'):
    global ox,oy
    ox=oy=0
    text_relief(s,[P@V((p[0],p[1],p[2]-j*gap)) for j in range(len(s))],size,P.to_3x3()@M.Rotation(pi/2,3,'X'),mat,dest,.024,.0045,'楼栋浮雕',style)
def decor14(m,c,x,y,z):
    m.rect((x,y+.05,z),(.886,.421,.523),air14)
    m.rect((x-.10,y-.167,z),(.53,.027,.429),grill14)
    for i in range(7):m.rect((x-.1,y-.19,z-.178+i*.059),(.548,.029,.012),air14)
    m.rect((x+.281,y-.173,z+.121),(.17,.031,.049),blue13)
    m.rect((x+.234,y-.173,z+.052),(.085,.031,.015),banner)
    for s in [-1,1]:
        m.rect((x+.49*s,y+.067,z),(.043,.625,.736),rail)
        m.rect((x+.49*s,y-.259,z),(.044,.037,.751),rail)
    for j in range(4):m.rect((x,y-.257,z-.21+j*.145),(1,.035,.019),rail)
    m.rect((x,y+.04,z-.34),(1.069,.695,.071),bal14)
def shirt(m,x,y,h,theta,mt):
    a=cos(theta);b=sin(theta)
    def local(u,v,z):return (x+u*a-v*b,y+u*b+v*a,h+z)
    rod14(m,local(0,0,0),local(0,0,-.083),.008,rail)
    length=rh14.uniform(.65,.923)
    for s in [-1,1]:
        rod14(m,local(0,0,-.08),local(.18*s,0,-.184),.009,rail)
        m.patch([local(.055*s,0,-.122),local(.186*s,.023,-.156),local(.30*s,.026,-.342),local(.187*s,.026,-.402)],mt)
    for j in range(5):
        u=j*.070-.175
        def point(t,v):return local(t,.026*sin(48*t)+.033*v,-.142-v*length+.019*cos(t*25)*v)
        m.patch([point(u,1),point(u+.07,1),point(u+.07,0),point(u,0)],mt)
def flower14(m,x,y,z,w):
    m.rect((x,y,z+.094),(w,.41,.197),bot14[0])
    foliage=random.Random(int(abs(x*23531+z*29627)))
    for i in range(int(w*13.5)):
        u=x-w*.49+.074*i
        v=y+foliage.uniform(-.213,.198)
        stem=V((u,v,z+.12))
        for r in range(3):
            ang=foliage.uniform(0,tau)
            end=stem+V((.162*cos(ang),.162*sin(ang),foliage.uniform(.169,.41)))
            a=V((-.064*sin(ang),.064*cos(ang),0))
            b=V((0,0,.026))
            m.patch([stem,stem.lerp(end,.56)+a,end,stem.lerp(end,.56)-a+b],foliage.choice(bot14))
    for j in range(int(w*4)):
        u=x-w*.5+j*.25+.095
        m.ell((u,y+rh14.uniform(-.084,.084),z+.187),(.221,.237,rh14.uniform(.141,.23)),rh14.choice(bot14),6,3,.21)
def pane14(m,x,y,z,w,h,mt,tilt=0.):
    A=M.Rotation(-tilt,3,'X')
    def block(u,v,t,du,dv,dt,mat):
        m.rect(V((x,y,z))+A@V((u,v,t)),(du,dv,dt),mat,A)
    block(0,0,-.5*h,w,.035,h,mt)
    for s in [-1,1]:
        block(s*(w-.037)*.5,-.027,-h*.5,.037,.042,h,mull14)
        block(0,-.027,-h*.5+s*.5*(h-.043),w,.045,.043,mull14)
def forestair(m,x,y,sg):
    # Two continuous parapets, a short level break in the tread.
    def pt(t,off,extra=0):
        return (x+sg*t,y+off,3.72-max(0,min(t,4.26))*1.86/4.26-max(0,t-5.46)*1.86/4.26+extra)
    for t1,t2,n in [(-2.18,0,1),(0,4.26,12),(4.26,5.46,1),(5.46,9.72,12)]:
        d=(t2-t1)/n
        for j in range(n):m.rect(pt(t1+(j+.5)*d,0,-.047),(d+.014,2.01,.226),stone14)
        for s in [-1,1]:
            for z,w,h,mt in [(-.167,.243,.382,ivory14),(.392,.171,.866,plinth14),(.844,.174,.052,shade14)]:
                bar14(m,pt(t1,s*1.021,z),pt(t2,s*1.021,z),w,h,mt)
            rod14(m,pt(t1,s*1.021,1.04),pt(t2,s*1.021,1.04),.032)
            for j in range(3):rod14(m,pt(t1+(t2-t1)*j/3,s*1.021,.82),pt(t1+(t2-t1)*j/3,s*1.021,1.04),.021)
        bar14(m,pt(t1,0,-.19),pt(t2,0,-.19),2,.24,bal14)
    m.rect(pt(5.01,0,-1.03),(1.01,1.91,1.74),ivory14)
    for a in range(12):
        t=5.46+(a+.5)*4.26/12
        p=pt(t,0)
        m.rect((p[0],p[1],p[2]/2),(.358,1.984,p[2]),ivory14)
    m.rect((x-sg*1.073,y+1.55,3.59),(2.23,1.21,.26),stone14)
    zoom14(m,x-2.18*sg,x,y-1.022,3.72,.96,.14)


def canteen14(k,co,P,anchor):
    m=Mesh();de=Mesh();det=Mesh()
    rect14(m,-14.11,14.11,1.85,19,-.088,3.61,gran14)
    rect14(m,-14.28,14.28,-.04,19.34,3.456,3.72,ivory14)
    rect14(m,-14.38,14.38,-.165,.454,3.47,4.238,plinth14)
    rect14(m,-14.39,14.39,-.182,.51,4.228,4.291,ceramic)
    rect14(m,-14.41,14.41,-.124,.524,3.41,3.495,shade14)
    rect14(m,-14.095,14.095,.806,1.91,-.05,.41,gran14)
    rect14(m,-14.24,14.24,.454,.96,3.65,4.16,stone14)
    for j in range(29):
        m.rect((j-14,-.172,3.858),(.012,.02,.728),ceramic)
    for s in [-1,1]:
        for z,t in [(1.7,3.4),(5.39,3.49)]:
            m.rect((14.03*s,10.25,z),(.28,17.47,t),bal14)
        rect14(m,s*14.03-.08,s*14.03+.08,0,19.22,3.48,4.27,plinth14)
        for y0 in [4.36,13.45]:
            x=s*14.24
            m.rect((x,y0,1.77),(.3,4.3,3.51),mull14)
            for j in range(4):
                y=y0+(j-1.5)*1.015
                m.rect((x+s*.178,y,1.356),(.07,.963,2.524),glass14[3+j%3])
                m.rect((x+s*.192,y,2.96),(.08,.961,.586),dine14[1])
                m.rect((x+s*.237,y,1.26),(.044,1,.094),jade)
                m.rect((x+s*.258,y+.36,1.14),(.04,.04,.64),rail)
            m.rect((x+s*.36,y0,3.285),(.8,4.56,.11),por)
            m.rect((x+s*.57,y0,3.2),(.064,3.78,.061),strip)
    # Public facade, four banks of powder-coated glazing, mixed project-out vents.
    for bay in range(4):
        x=(bay-1.5)*6.82
        m.rect((x,1.33,1.928),(6.62,.549,3.09),mull14)
        m.rect((x,.754,.232),(6.71,.911,.575),gran14)
        flower14(det,x,.546,.515,6.43)
        for j in range(7):
            cx=x+(j-3)*.877
            m.rect((cx,1.012,1.02),(.845,.062,1.13),rh14.choice(obsc14))
            m.rect((cx,1.042,1.942),(.854,.059,.823),rh14.choice(dine14))
            m.rect((cx,1.015,2.564),(.85,.051,.414),rh14.choice(dine14))
            angle=rh14.uniform(.42,.72) if rh14.random()<.395 else 0.
            pane14(de,cx,.99,2.286,.824,.739,awning if angle else rh14.choice(dine14),angle)
            m.rect((cx+.433,.947,1.94),(.056,.141,2.984),mull14)
            if angle:
                rod14(de,(cx+.365,.96,1.66),(cx+.365,.996-.674*sin(angle),2.286-.674*cos(angle)),.012)
            for g in range(8):
                m.rect((cx,.944,2.834+g*.077),(.865,.155,.034),lam14,R14(.23,3,'X'))
        for height in [1.497,2.314,2.758,3.388]:
            m.rect((x,.948,height),(6.36,.132,.069),mull14)
        for s in [-1,1]:m.rect((x+3.09*s,.93,1.97),(.069,.15,2.954),trim14)
    for j in range(5):
        x=(j-2)*6.82
        m.rect((x,1.164,1.73),(.64 if j!=2 else 1.088,1.023,3.57),gran14)
        m.rect((x,1.16,5.29),(.55,.679,3.29),soffit14)
        m.rect((x,3.759,5.29),(.35,.35,3.26),bal14)
        m.rect((x,2.509,6.712),(.563,4.805,.41),soffit14)
        if j in (1,3):
            rod14(m,(x-.206,.679,0),(x-.206,.679,3.46),.057,water14)
            for z in [.64,1.88,3.12]:rod14(m,(x-.206,.679,z),(x-.206,.679,z+.044),.072,rail)
        if j in (2,4):
            m.rect((x,.637,1.873),(.547,.041,.732),orange)
            for i in range(4):m.rect((x,.613,2.02-i*.087),(.371,.023,.021),ink)
    for j in range(2):
        x=(j-.5)*13.698
        if k==3 or j==0:
            flower14(det,x,.336,4.286,13.46)
            zoom14(m,x-6.78,x+6.78,.81,3.72,1.02,.135)
        else:
            flower14(det,x+1.668,.378,4.286,9.78)
            zoom14(m,x-3.37,x+6.76,.81,3.72,1.02,.135)
    rect14(m,-13.92,13.92,6.31,18.75,3.66,6.892,bal14)
    for j in range(13):
        x=(j-6)*2.047
        de.rect((x,6.17,5.17),(1.924,.31,1.54),rh14.choice(dine14))
        de.rect((x,5.8,4.56),(2.033,.889,.122),steel14)
        de.rect((x,5.911,6.077),(1.961,.66,.25),plinth14)
        de.rect((x,5.824,5.93),(1.68,.041,.064),pilot)
        de.rect((x,2.926,4.506),(1.481,.656,.061),flooring)
        de.rect((x,2.926,4.1),(.17,.28,.786),slit)
        for dy in [-.607,.607]:
            for dx in [-.461,.461]:
                de.cyl((x+dx,2.926+dy,3.725),(x+dx,2.926+dy,4.134),.041,rail,7)
                de.cyl((x+dx,2.926+dy,4.135),(x+dx,2.926+dy,4.21),.158,jade,9)
        if j%2==0:
            m.rect((x,2.875,6.414),(1.328,.117,.076),strip)
    for j in range(4):light(P,((j-1.5)*6.82,2,6.35),257,3,'fff2cd',39)
    rect14(m,-14.034,14.034,.093,13.465,6.536,7.23,bal14)
    rect14(m,-14.12,14.12,.014,1.01,6.43,6.54,plinth14)
    if k!=3:
        forestair(m,2.987,-1.589,1)
    else:
        # return the final side stair round the end of the podium
        aux=Mesh();forestair(aux,4.0,-1.485,1)
        place(aux,'末端外梯',co,P@pose(14.2,0,pi/2))
    place(m,'食堂外墙 · 柱廊 · 檐口与踏步',co,P)
    place(de,'开启扇 · 架空层餐桌与出餐窗',co,P)
    place(det,'食堂外窗花池',co,P)
    # A single common living deck with an open break between restaurant boxes.
    if k:
        m=Mesh()
        left=all14[k-1]
        def quad(d1,d2,z,mt,reverse=False):
            v=[left@V((14.111,d1,z)),P@V((-14.111,d1,z)),P@V((-14.111,d2,z)),left@V((14.111,d2,z))]
            m.patch(v[::-1] if reverse else v,mt)
        quad(0,16,3.72,paving);quad(0,16,3.468,under,True)
        for d in [0,15.94]:
            for z,w,h,mt in [(3.826,.212,.797,plinth14),(4.244,.208,.082,ceramic),(4.774,.066,.066,rail)]:
                a=left@V((14.108,d,z));b=P@V((-14.108,d,z));m.span(a,b,w,h,mt)
            for r in range(60):
                t=r/59
                v=a.lerp(b,t)
                m.rect((v.x,v.y,4.491),(.033,.03,.592),rail)
        place(m,'架空层 · 连接平台 '+str(k),HOUSES)

def half14(k,s,co,P):
    m=Mesh();w=Mesh();a=Mesh();thin=Mesh();fine=Mesh()
    key='左' if s<0 else '右'
    T=P@M.Rotation(-s*radians(hinge),4,'Z')
    xc=s*7.26
    m.rect((xc,6.76,14.876),(13.676,9.18,15.72),ivory14)
    for fl in range(5):
        z=7.157+fl*3.078
        # continuous floors, rails and transverse ledges
        m.rect((xc,5.417,z),(13.76,11.1,.216),bal14)
        m.rect((xc,-.112,z+.046),(13.714,.179,.238),ivory14)
        m.rect((xc,-.137,z-.084),(13.649,.079,.048),gran14)
        for n in [-1,1]:
            x=xc+n*3.32
            wallmt=rh14.choice([red01,red02]) if fl<3 else grey14
            if fl==4 and s==-1 and n==1:wallmt=stone14
            m.rect((x,1.212,z+1.23),(3.296,2.113,2.32),wallmt)
            for row in range(6):
                # glazed brick accents interrupt the satin band
                for tile in range(3):
                    dx=rh14.uniform(-1.39,1.39)
                    fine.rect((x+dx,.1493,z+.2344+row*.298),(.143,.013,.035),ceramic if fl<3 else gran14)
            m.rect((x,1.21,z+2.954),(3.31,2.158,.316),wallmt)
            for d in [-1,1]:
                m.rect((x+1.475*d,.956,z+2.408),(.358,1.68,.901),wallmt)
                m.rect((x+1.666*d,.951,z+1.557),(.086,1.741,3.036),wallmt)
            w.rect((x,.278,z+2.475),(2.71,.17,.886),ink)
            w.rect((x,.109,z+2.12),(2.76,.231,.079),mull14)
            if not (fl==4 and s==-1 and n==1):
                for t in [-1,0,1]:
                    u=x+t*.869;mt=rh14.choice(on14 if rh14.random()<.33 else glass14)
                    ang=rh14.uniform(.16,.42) if rh14.random()<.32 else 0
                    pane14(w,u,.13,z+2.839,.845,.665,mt,ang)
            else:
                w.rect((x,.061,z+2.061),(3.291,.097,1.699),stone14)
                letters14('ABCD'[k],(x,-.035,z+1.934),0,2.156,T,co,bronze14,'arialbd')
            for u in (x-1.56,x+1.56):m.rect((u,.105,z+1.05),(.019,.017,1.84),tilejoint)
        for j,(offset,width) in enumerate([(-5.849,1.742),(0,3.347),(5.849,1.742)]):
            x=xc+offset
            w.rect((x,2.106,z+1.375),(width,.145,2.63),rh14.choice(off14))
            for d in [-1,1]:
                w.rect((x+d*width*.246,2.026,z+1.465),(width*.461,.066,2.33),rh14.choice(glass14 if rh14.random()<.68 else on14))
                w.rect((x+d*width*.489,1.923,z+1.453),(.061,.177,2.725),bright)
            zoom14(a,x-width*.5,x+width*.5,-.072,z+.111,1.018,.129)
            if j!=1:railingSide(a,x+copysign(width*.456,offset),-.064,2.147,z+.11,1.016)
            for u in ([x-.939,x+.939] if j==1 else [x+copysign(.189,-offset)]):
                if rh14.random()>.099:decor14(fine,k,u,.241,z+2.526)
            rod14(a,(x-width*.5,.48,z+2.217),(x+width*.5,.48,z+2.217),.017)
            if rh14.random()<.85:
                cnt=rh14.randint(2,5 if j==1 else 3);b=rh14.uniform(-.23,.23)
                for i in range(cnt):
                    u=x+b+(i-(cnt-1)/2)*rh14.uniform(.198,.31)
                    shirt(thin,u,.48+rh14.uniform(-.063,.071),z+2.216,rh14.uniform(-.8,1.2),rh14.choice(clothes14))
            if rh14.random()<.26:
                w.rect((x,.168,z+.502),(.769,.09,.823),rh14.choice(clothes14))
        for u in [xc,xc-6.65,xc+6.65]:
            m.rect((u,.626 if abs(u)<11 else 1.947,z+1.55),(.139,1.662 if abs(u)<11 else .308,3.071),ivory14)
    for d in [-1,1]:
        x=xc+d*6.51
        m.rect((x,-.401,11.763),(.503,.833,9.68),shade14)
        for j in range(12):
            fine.rect((x,-.836,7.331+j*.782),(.538,.099,.028),ceramic)
        for j in range(10):
            fine.rect((x-.226+.05*j,-.827,11.779),(.011,.031,9.612),ceramic)
    for z in [7.164,16.264]:
        m.rect((xc,-.431,z),(13.61,.834,.592),shade14)
        m.rect((xc,-.824,z+.289),(13.667,.119,.074),plinth14)
        for j in range(19):m.rect((xc-6.47+j*.716,-.852,z),(.012,.009,.543),ceramic)
    # central riser, vent caps, rain chain and electrical conduits
    for x in [xc-.119,xc+.106]:
        rod14(a,(x,-.23,7),(x,-.23,23.81),.049,lam14)
        for j in range(10):rod14(a,(x,-.23,7.32+j*1.54),(x,-.23,7.38+j*1.54),.064,steel14)
    m.rect((xc,5.221,22.712),(13.885,11.178,.34),bal14)
    m.rect((xc,5.223,22.893),(13.72,10.824,.074),roof14)
    m.rect((xc,-.139,23.006),(13.911,.346,.824),ivory14)
    m.rect((xc,-.172,23.438),(13.918,.392,.074),bal14)
    for x in (xc-.13,xc+5.08,xc-5.08):
        a.cyl((x,.99,22.887),(x,.99,23.964),.065,rail,9)
    zoom14(a,xc-6.8,xc+6.8,.253,23.32,.667,.64,rail)
    m.rect((xc,11.318,15.137),(13.48,.198,16.378),ivory14)
    for j in range(5):
        for i in range(5):
            w.rect((xc+(i-2)*2.6,11.452,8.545+j*3.078),(2.04,.092,1.64),rh14.choice(glass14))
    for col,n in [(m,'围护与红陶外框'),(a,'栏杆与落水管'),(w,'窗组与晾台'),(thin,'晾晒织物'),(fine,'外机与折边')]:
        place(col,key+'翼 · '+n,co,T)


def wings14(k,co,P):
    m=Mesh();w=Mesh();l=Mesh()
    for s in (-1,1):
        T=P@R14(-s*radians(hinge),4,'Z')
        # End wall and the lit sign cover the outside edge of each front block.
        end=Mesh()
        x=s*14.129
        end.rect((x,6.822,15.081),(.271,9.354,16.386),ivory14)
        for j in range(6):
            z=7.10+3.078*j
            end.rect((x+s*.136,6.828,z),(.012,9.331,.029),deep)
            if j<5:
                end.rect((x+s*.192,10.16,z+1.474),(.06,1.305,2.291),gran14)
                end.rect((x+s*.22,10.16,z+1.512),(.046,1.223,2.19),rh14.choice(glass14))
                for u in range(8):end.rect((x+s*.256,9.621+u*.152,z+.881),(.023,.026,.965),rail)
                end.rect((x+s*.26,10.16,z+1.352),(.061,1.264,.052),rail)
        end.rect((x,6.822,23.331),(.476,9.502,.173),bright)
        end.rect((x,6.821,7.167),(.427,9.428,.46),bal14)
        place(end,'山墙与侧窗',co,T)
        if k in (0,3) and ((s<0 and k==0) or (s>0 and k==3)):
            anchor=T@pose(x+s*.252,4.998,s*pi*.5)
            letters14(words15['apart'][0 if k==0 else 1],(0,0,18.686),3.286,2.146,anchor,co,bronze14)
    m.rect((0,6.64,15.15),(1.02,11.67,16.215),grey14)
    for j in range(5):m.rect((0,.734,8.46+j*3.078),(.91,.209,1.91),rh14.choice(glass14))
    # Set-back white blocks. Only the exterior is represented.
    z0=4.5
    # Recessed base and paired square columns support the white volume.
    m.rect((0,29.639,1.97),(42.41,10.855,4.01),gran14)
    for i in range(7):
        x=(i-3)*7.08
        m.rect((x,20.67,2.228),(.972,1.029,4.621),bal14)
        if i<6:
            for j in range(6):
                u=x+.89+j*1.051
                w.rect((u,24.089,1.879),(.988,.267,3.51),rh14.choice(glass14))
                w.rect((u,23.936,2.852),(1.037,.085,.084),rail)
            m.rect((x+3.54,23.884,3.688),(7.06,.838,.224),por)

    m.rect((0,29.004,16.864),(43.45,11.718,26.653),ivory14)
    for j in range(8):
        z=z0+3.104*j
        m.rect((0,27.433,z),(43.837,15.06,.234),bal14)
        m.rect((0,20.105,z),(43.915,.579,.384),bright)
        for i in range(12):
            u=(i-5.5)*3.543
            w.rect((u,22.991,z+1.56),(3.365,.357,2.908),soffit14)
            w.rect((u-.68,22.746,z+1.367),(1.068,.154,2.431),rh14.choice(on14 if (i+j*5+k)%4==1 else glass14))
            w.rect((u+.838,22.733,z+1.94),(1.446,.153,1.128),rh14.choice(glass14))
            w.rect((u+.856,22.621,z+1.954),(.059,.086,1.119),frame)
            w.rect((u,20.524,z+2.856),(1.795,.117,.017),pilot if j%3==2 and i%2==0 else frame)
            w.rect((u,34.925,z+1.487),(2.806,.143,1.74),rh14.choice(glass14))
            w.rect((u,35.003,z+1.487),(.062,.085,1.707),ivory14)
        for u in [-21.55,-14.162,-7.08,0,7.08,14.162,21.55]:
            m.rect((u,21.474,z+1.548),(.252,3.03,3.112),ivory14)
        zoom14(w,-21.67,21.67,20.188,z+.102,1.013,.202)
        for s in [-1,1]:
            x=s*21.721
            for y in [24.75,28.29,32.5]:
                w.rect((x,y,z+1.468),(.111,1.498,1.694),rh14.choice(glass14))
            m.rect((s*21.75,21.58,z+1.527),(.52,3.81,3.15),ivory14)
    m.rect((0,27.336,29.467),(44.21,15.58,1.413),ivory14)
    m.rect((0,27.334,30.195),(44.33,15.83,.12),por)
    m.rect((0,27.36,30.302),(43.668,15.205,.131),roof14)
    for x in (-20.47,-10,0,10,20.47):
        rod14(m,(x,19.785,29.799),(x,19.785,30.877),.039,rail)
    rod14(m,(-21.931,19.785,30.877),(21.931,19.785,30.877),.035,rail)
    wallx=[-12.66,10.25,-10.25,12.9][k]
    m.rect((wallx,20.37,17.551),(4.65,3.177,27.4),ceramic)
    m.rect((wallx,20.62,1.972),(4.189,2.969,4.089),gran14)
    m.rect((wallx,20.386,31.327),(4.82,3.462,.161),ivory14)
    m.rect((wallx+2.524,20.797,17.581),(.383,4.04,27.46),ivory14)
    for j in range(8):
        z=4.57+j*3.11
        m.rect((wallx+3.589,20.505,z),(1.969,3.435,.215),bright)
        m.rect((wallx+3.589,20.333,z+2.886),(1.047,.116,.093),strip if j in (1,4,7) else bright)
        zoom14(w,wallx+2.427,wallx+4.547,18.859,z+.108,1.011,.144)
        railingSide(w,wallx+4.476,18.888,21.989,z+.105)
    for u in [wallx-2.12,wallx+2.119]:
        rod14(l,(u,18.72,4.026),(u,18.72,31.17),.042,water14)
        for z in [4.49,10.7,16.91,23.12,29.33]:
            rod14(l,(u,18.713,z-.04),(u,18.713,z+.04),.058,rail)
    m.rect((wallx+3.58,20.59,31.212),(2.538,3.731,.249),ivory14)
    for j in range(8):
        z=4.57+j*3.11
        rod14(l,(wallx+4.399,20.968,z),(wallx+4.399,20.968,z+3.1),.064,water14)
        m.rect((wallx+3.585,19.317,z+2.948),(1.629,.123,.064),pilot)
    for j in range(2):
        m.rect((wallx-.78+j*1.516,18.711,7.996),(1.08,.122,1.37),warm)
        for ln in range(7):
            m.rect((wallx-.78+j*1.516,18.643,8.421-ln*.146),(.864,.017,.036),gran14)
    letters14('ABCD'[k],(wallx+.285,18.634,13.311),0,1.373,P,co,bronze14,'arial')
    m.rect((0,15.722,15.176),(7.535,9.876,21.7),ivory14)
    m.rect((0,15.722,2.158),(7.084,9.41,4.34),gran14)
    m.rect((0,15.331,27.137),(6.266,6.938,5.538),ceramic)
    m.rect((0,15.331,29.942),(6.47,6.99,.127),panel)
    for s in [-1,1]:
        m.rect((s*3.82,15.698,15.21),(.187,7.748,21.63),ivory14)
        m.rect((s*3.93,15.681,27.142),(.052,3.84,4.613),red01)
        for j in range(7):
            z=5.23+3.078*j
            w.rect((s*3.931,14.66,z+1.44),(.049,3.537,1.859),rh14.choice(glass14))
        m.rect((-s*16.074,30.182,31.269),(8.827,5.2,3.843),red01 if s*wallx>0 else bal14)
        m.rect((-s*16.074,30.182,33.233),(9.009,5.34,.166),bal14)
        w.rect((-s*16.074+2.72,27.513,31.498),(1.612,.132,2.172),glass14[3])
    for u in (-6.25,6.25):
        x=wallx+u
        l.cyl((x,23.16,30.35),(x,23.16,31.869),1.118,rail,24)
        l.cyl((x,23.16,31.832),(x,23.16,31.997),1.123,air14,24,.45)
        for he in [30.482,30.8,31.12,31.674]:
            l.cyl((x,23.16,he),(x,23.16,he+.047),1.141,steel14,24)
        rod14(l,(x,23.16,31.979),(x,23.16,32.422),.043,rail)
        rod14(l,(x,23.16,32.422),(x,21.736,32.422),.043,rail)
        rod14(l,(x,21.736,32.422),(x,21.736,30.335),.043,rail)
    m.rect((0,7.5,24.142),(6.232,3.362,2.463),ceramic)
    m.rect((0,7.55,25.426),(6.31,3.59,.142),bal14)
    # Roof utility detail: silver cylinders, conduit elbows, racks, PV.
    for u in [-2.63,1.58]:
        l.cyl((u,15.6,29.92),(u,15.6,31.02),.555,rail,16)
        for v in [30.1,30.79]:l.cyl((u,15.6,v),(u,15.6,v+.057),.577,steel14,16)
    for j in range(3):
        x=j*1.381-.92;y=5.74
        rod14(l,(x,y,22.889),(x,y,26.49),.073,rail)
        rod14(l,(x,y,26.49),(x,10,26.49),.073,rail)
        rod14(l,(x,10,26.49),(x,10,23.04),.073,rail)
    for s in [-1,1]:
        for y in [3.313,7.579]:
            for j in range(6):
                x=s*(4.118+1.536*j)
                l.rect((x,y,23.482),(1.464,3.362,.076),cold[2],R14(.174,3,'X'))
                l.rect((x,y+1.45,23.306),(1.44,.089,.889),rail)
                l.rect((x,y-1.6,23.109),(1.434,.097,.478),rail)
                for i in range(3):l.rect((x,y+(i-1)*.828,23.523+(i-1)*.146),(1.465,.029,.023),drip)
    place(m,'后栋 · 白色廊檐与红色竖墙',co,P)
    place(w,'后栋 · 细杆与蓝玻窗扇',co,P)
    place(l,'屋面 · 光伏板与明管',co,P)
all14=[]
for k in range(4):
    aa=radians(spacing*(k-1.5))
    P=pose(46+radius*sin(aa),232-radius*(1-cos(aa)),-aa)
    all14.append(P)
    sub=collection(['A','B','C','D'][k]+'  '+['A食堂','B食堂','C食堂','教工食堂'][k]+'与宿舍外观',HOUSES)
    canteen14(k,sub,P,None)
    half14(k,-1,sub,P);half14(k,1,sub,P)
    wings14(k,sub,P)
