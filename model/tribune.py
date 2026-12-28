# A shallow grandstand with exposed rounded open-web frames and a central podium.
# The single ridge canopy reaches forward in long trusses from the concrete tiers.
pebble15=solid('坐阶 · 冷调清水混凝土','b6b5b3',.78,stain=(1.62,'878683'),bump=(41,.26,.013))
risers15=solid('坐阶 · 暗面混凝土','9a9c9b',.79,stain=(2.18,'777979'),bump=(33,.29,.018))
sidewall15=solid('看台 · 乳灰小砖','e1e0da',.67,stain=(2.68,'b7b6b4'),bump=(51,.13,.017))
truss15=solid('雨棚 · 暖灰圆钢管','cfccc7',.37,.27,stain=(1.72,'9f9c9a'))
skin15=solid('屋面 · 压型铝镁板','dbdbda',.54,.17,stain=(.59,'b7b6b3'),bump=(81,.047,.018))
paint15=solid('主席台 · 中国红哑光','b52924',.52,.12,stain=(1.7,'8d201c'))
saffron15=swatches('台下暖黄陶砖','c48d63 c9976a d29e6e d89e6f c8966f d8a074 d19f72 c88c61 c9966d',rough=.63,stain=(2.46,'ae7655'),bump=(70,.08,.008))
joints15=solid('主席台 · 灰米砖缝','ab917d',.72)
fabric15=solid('主席台 · 酒红色织物','b01928',.71,stain=(7,'8a131e'),bump=(103,.14,.009))
fold15=solid('台裙阴影','7c1721',.71)
metal15=solid('观众席 · 亮银管','c5c8ca',.26,.65,coat=.143)
lk15=solid('螺栓 · 镀锌钢','797871',.34,.63)
wine15=solid('钟面 · 深枣红','682c38',.48)
lamp15=solid('灯座 · 暖白灯珠','eee7d6',.34,emit=('ffedc1',11.,.287))
shade15=solid('挑棚 · 米灰面层','e4e3dd',.43,.19,stain=(.58,'ccc7bf'))
lightt15=solid('脚灯 · 玉白','eee2d6',.38,emit=('ffd9ad',2.1,.114))
standbox=solid('看台 · 湿灰细砖','8e8b84',.73,stain=(3.1,'605d5b'))
hedge15=swatches('看台灌木底色','2d5324 315423 365729 485e28 305524 355727',rough=.82)
def stairblock15():
    m=Mesh();step=Mesh();f=Mesh();sig=Mesh()
    for s in [-1,1]:
        U=t15@M.Diagonal((s,1,1,1))
        # Store physical rows in mesh coordinates. No fixed bucket seating in this study.
        m=Mesh();step=Mesh();f=Mesh();sig=Mesh()
        cub(m,10.32,39.11,-.553,14.871,-.02,1.313,sidewall15)
        cub(m,10.304,39.113,-.69,-.514,.049,.213,standbox)
        cub(m,10.311,39.13,-.651,-.21,1.209,1.353,low15)
        for x in range(11,40):cub(m,x,x+.013,-.573,-.54,.221,1.297,risers15)
        for z in [.49,.799,1.103]:cub(m,10.329,39.115,-.57,-.53,z,z+.012,post15)
        for j in range(11):
            a,b=.817+.934*j,1.751+.934*j
            h=1.376+.409*j
            cub(step,10.304,39.107,a,b+.001,.01,h,risers15)
            cub(step,10.302,39.123,a-.022,b+.005,h,h+.068,pebble15)
            cub(step,10.341,39.11,a-.042,a-.008,h-.024,h+.04,low15)
            cub(step,10.399,39.11,a-.043,a-.038,h+.04,h+.095,sidewall15)
            # Recessed lower nosing and chamfered brushed-metal edges
            cub(step,10.365,39.118,a-.035,a-.023,h-.173,h-.133,standbox)
            for u in [10.43,24.414,37.991]:
                cub(step,u,u+1.07,a+.494,b+.008,h+.015,h+.25,pebble15)
                cub(step,u-.001,u+1.07,a+.491,a+.521,h+.205,h+.266,sidewall15)
                for k in range(3):cub(step,u,u+1.073,a+.561+.035*k,a+.575+.035*k,h+.25,h+.255,slat15)
            for i in range(14):
                x=11.417+i*1.952
                cub(step,x,x+.011,a-.03,b,h+.069,h+.0715,standbox)
            for x in [10.36,39.075]:
                cub(step,x-.061,x+.061,a-.03,b+.025,h-.111,h+.356,paint15)
            for x in [12.4,23.93,26.54,37.41]:
                sig.rect((x,a+.03,h+.098),(.26,.045,.041),paint15)
        # Far gallery, ceramic retaining wall and side return
        cub(m,10.272,39.132,11.047,15.02,-.04,5.897,risers15)
        cub(m,10.26,39.121,11.042,15.058,5.897,5.995,pebble15)
        cub(m,10.26,39.13,14.851,15.018,5.946,7.271,sidewall15)
        cub(m,10.27,39.14,14.805,15.116,7.245,7.345,paint15)
        for i in range(6):
            x=13.96+i*4.169
            m.rect((x,15.034,2.365),(3.67,.3,4.37),slit)
            for j in range(4):
                m.rect((x-1.32+j*.88,15.213,2.524),(.822,.043,2.521),r15.choice(glass))
            m.rect((x,15.286,2.83),(3.74,.05,.069),frame)
        # Rails follow the profile and turn back at the landings.
        divider(f,(10.57,-.434,1.353),(38.78,-.434,1.353),1.012,.137,1.524,metal15,1)
        for x in (39.053,10.332):
            divider(f,(x,.618,1.632),(x,11.407,6.233),1.014,.164,1.34,metal15)
            divider(f,(x,11.405,6.233),(x,14.87,6.233),1.014,.16,1.69,metal15)
        for x in (11.655,24.298,25.57,37.852):
            tube(f,(x,1.166,2.467),(x,11.46,6.939),.031,rail15)
            for p in range(7):
                y=1.166+p*10.294/6
                tube(f,(x,y,1.22+p*.723),(x,y,2.467+p*.745),.025,rail15)
                tube(f,(x,y,1.377+p*.731),(x,y,1.459+p*.731),.046,post15)
        for k in range(8):
            x=11.595+k*3.634
            sig.rect((x,-.581,.72),(.263,.067,.213),post15)
            sig.rect((x,-.618,.72),(.186,.034,.124),lightt15)
        # End planting. The runners' lanes themselves remain unobstructed.
        for j in range(3):
            x=39.619+j*1.28;y=3.78+j*.82;v=.48+.4*j
            cub(m,x-.64,x+.64,y-4.08,y+4.09,.003,v,sidewall15)
            cub(m,x-.715,x+.695,y-4.162,y+4.133,v-.084,v+.047,low15)
            for t in range(19):
                m.ell((x+.066*cos(t*7.12),y-3.81+t*.413,v+.37),(.627,.431,.478+r15.uniform(-.097,.08)),r15.choice(hedge15),9,6,.12)
        for mesh,n in [(m,'浅灰矮墙和侧翼'),(step,'阶梯坐席与踏步'),(f,'观众席银色防护栏'),(sig,'脚灯和红色分区条')]:
            if s<0:
                mesh.v=[(-x,y,z) for x,y,z in mesh.v]
                mesh.f=[face[::-1] for face in mesh.f]
            place(mesh,('左区' if s<0 else '右区')+' · '+n,TLS,t15)
stairblock15()
def platform15():
    base=Mesh();f=Mesh();m=Mesh();lights=Mesh()
    cub(base,-10.482,10.482,-1.076,15.011,-.022,2.38,joints15)
    cub(base,-10.528,10.528,-1.152,14.9,2.381,2.449,low15)
    cub(base,-10.614,10.614,-1.231,-.946,.039,.21,standbox)
    # Naturally varied warm tile facing, light bevel and white tubular railing
    for row in range(6):
        for j in range(34):
            x0=-10.484+j*.6166
            base.rect((x0+.304,-1.099,.3982+row*.358),(.609,.049,.353),r15.choice(saffron15))
    for x in [-10.459,10.459]:
        for j in range(11):
            for row in range(6):
                base.rect((x+math.copysign(.04,x),-.781+j*.612,.398+row*.358),(.042,.605,.352),r15.choice(saffron15))
    # Doubled handrail over the front and both returns
    for x in (-10.416,10.416):
        divider(f,(x,-1.083,2.424),(x,5.983,2.424),1.058,.139,1.243,metal15)
    for t in [2.53,3.179,3.487]:
        tube(f,(-10.486,-1.106,t),(10.486,-1.106,t),.039 if t>3.4 else .023,metal15,12)
    for j in range(145):
        x=-10.434+j*20.868/144
        if j%8==0:
            tube(f,(x,-1.107,2.439),(x,-1.107,3.471),.037,metal15,10)
            tube(f,(x,-1.107,2.446),(x,-1.107,2.593),.058,anchor15,10)
            tube(f,(x,-1.107,2.461),(x,-1.107,2.481),.102,metal15,12)
        else:tube(f,(x,-1.109,2.522),(x,-1.109,3.177),.017,metal15,8)
    # Narrow red cloth strip, three levels, round name plaques
    for k in range(3):
        y=-.569+k*1.955;h=2.45+k*.31
        if k:cub(m,-10.348,10.348,y-.12,6.51,2.39,h,pebble15)
        cub(m,-10.27,10.27,y,y+.611,h,h+.967,fabric15)
        cub(m,-10.351,10.351,y-.047,y+.71,h+.943,h+1.005,paint15)
        cub(m,-10.347,10.347,y-.03,y,h+.829,h+.865,redsilk)
        for j in range(181):
            x=-10.25+j*.1134
            m.rect((x,y-.014,h+.414),(.018,.031,.81),fold15 if j%5==0 else fabric15)
        for j in range(18):
            x=-9.64+j*1.137
            m.rect((x,y+1.061,h+.444),(.513,.547,.128),wine15)
            m.rect((x,y+1.273,h+.871),(.548,.123,.877),wine15,M.Rotation(-.11,3,'X'))
            for i in [-.221,.221]:
                tube(m,(x+i,y+.931,h),(x+i,y+.931,h+.42),.025,lk15)
                tube(m,(x+i,y+1.233,h),(x+i,y+1.233,h+.93),.025,lk15)
            if j%3!=1:
                m.rect((x+.091,y+.157,h+1.091),(.222,.028,.118),redsilk,M.Rotation(-.14,3,'X'))
                m.rect((x+.091,y+.135,h+1.091),(.147,.009,.015),white15)
                m.cyl((x-.263,y+.202,h+1.005),(x-.263,y+.202,h+1.203),.034,paleglass,10)
                m.cyl((x-.263,y+.202,h+1.193),(x-.263,y+.202,h+1.219),.024,paint15,10)
    # Pale background. The emblem is mounted on its own face after assembly.
    cub(m,-10.6,10.6,6.23,14.75,2.451,8.408,sidewall15)
    cub(m,-10.658,10.658,6.165,6.331,4.095,8.49,chalk15)
    for x in (-10.55,10.55):m.rect((x,6.155,6.319),(.109,.139,4.435),beam15)
    cub(lights,-10.286,10.28,6.011,6.201,7.335,8.545,coal15)
    for y in [7.289,8.592]:lights.rect((0,6.026,y),(20.74,.154,.086),slat15)
    for j in range(35):
        lights.rect((-10.232+j*.602,6.006,7.951),(.017,.027,1.19),slit)
    for e,n,c in [(base,'陶砖覆面与灰色压顶',TST),(m,'白墙、桌席与红色台裙',TST),(f,'主席台 · 双横杆与竖向小管',TST),(lights,'条形信息屏 · 息屏',TLSOUND)]:place(e,n,c,t15)
platform15()
runfile('badge15')
runfile('canopy15')
runfile('shop')
