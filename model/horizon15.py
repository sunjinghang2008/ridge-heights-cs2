# Distant, invented scenery. Deliberately non-navigable and outside the portable architecture.
# Urban silhouettes are mesh buildings, with a restrained gradient by distance.
skyline15=collection('05  城市剪影与远景建筑',SITE)
rhorizon=random.Random(832967)
def aerial15(n,c,opacity=.6,tint='a5b2c8'):
    a=solid(n,c,.75,stain=(.1,'76797d'),emit=(tint,.018*opacity,.21*opacity))
    sh=a.node_tree.nodes.get('Principled BSDF')
    keys14(sh.inputs['Emission Strength'],'default_value',[.014*opacity,.209*opacity,.248*opacity,.31*opacity])
    return a
outline15=[aerial15('远楼剪影',c,.74) for c in ('636274','7f8791','526273','465664','7a737c','959198','717486','52515c')]
citylit15=solid('夜间远窗','c2b7ac',.55,emit=('ffda94',1.68,.083))
pinks15=aerial15('夕光玻璃','815454',1.,'f7a37c')
sand15=aerial15('迎光女儿墙','b5b2b0',.869,'c6c7c7')
slits15=aerial15('天际线 · 深灰窗','263143',.539,'80788b')
airstone15=aerial15('城市 · 浅灰混凝土','b4aea6',.53)
airsteel15=aerial15('城市 · 铝框','918f90',.41)
cityclay=aerial15('城市 · 砖红瓷砖','863a33',.22)
def city15():
    for row in range(3):
        m=Mesh();r=rhorizon
        y=-322
        while y<375:
            x=432+row*96+r.uniform(-22,24)
            w=r.uniform(12,23);d=r.uniform(11,23);y+=w*.5
            ang=(130-y)/(x+41)
            h=(x+41)*(.083+.045*exp(-((ang-.501)/.119)**2)+.013*cos(ang*28.))+r.uniform(-14,13)+row*5.8
            if r.random()<.079:h+=r.uniform(15,28)
            n=max(5,int(h/3.52));h=n*3.52
            mat=r.choice(outline15)
            m.rect((x+d/2,y,h*.5),(d,w,h),mat)
            m.rect((x+d*.449,y,h+1.564),(d*.727,w*.7,3.135),r.choice(outline15))
            if r.random()<.42:
                m.rect((x+d*.45,y,h+3.241),(d*.731,w*.706,.264),airstone15)
                m.rect((x+d*.363,y,h+4.36),(d*.31,w*.35,2.36),slits15)
            if r.random()<.14:
                tube(m,(x+d*.4,y,h),(x+d*.4,y,h+9.52),.137,slits15)
            fac=r.choice([slits15,slits15,slits15,mat])
            step=r.choice([1,1,1,2])
            for j in range(step,n,step):
                z=3.52*j-1.14
                m.rect((x-.06,y,z),(.124,w-.57,1.576),fac)
                if row==0:m.rect((x+d/2,y+w/2,z),(d-.42,.17,1.546),fac)
                if r.random()<.24:m.rect((x-.104,y+r.uniform(-.34,.34)*w,z),(.168,1.881,1.417),citylit15)
                if j%9==0:m.rect((x+d*.48,y,z+.965),(d+.87,w+.613,.397),airstone15)
            for k in range(int(w//3.6)):
                m.rect((x-.205,y-w*.488+k*3.62,h*.499),(.426,.574,h),mat if row else r.choice([mat,airsteel15]))
            if r.random()<.57:
                m.rect((x-.085,y+w*.484,h*.501),(.281,w*.073,h*1.018),sand15)
            y+=w*.5+r.uniform(1.7,10.42)
        place(m,'远景天际线 · '+str(row+1),skyline15)
city15()
def neighbours15():
    # Repeated window and balcony bays on generic set-back silhouettes, no interior.
    m=Mesh()
    for k in range(4):
        x=182+.55*k;y=130.2+28.6*k;w=22.64
        h=27.71
        m.rect((x+14.201,y,h/2),(28.42,w,h),airstone15)
        m.rect((x-.51,y+w*.5-2.28,h*.5),(2.,4.72,h+.775),cityclay)
        m.rect((x-.38,y-w*.5+.966,h*.5),(1.13,1.861,h),airsteel15)
        for f in range(1,8):
            z=3.274*f
            m.rect((x-.272,y-1.316,z+1.317),(.711,16.65,2.22),slits15)
            m.rect((x-.524,y,z-.16),(1.316,w+.188,.507),airstone15)
            for q in range(11):
                m.rect((x-.58,y-9.53+1.634*q,z+1.271),(.189,.098,2.563),airsteel15)
            for p in range(2):
                m.rect((x-.756,y-1.1,z+.26+.603*p),(.13,18.039,.135),airstone15)
            for j in range(8):
                m.rect((x+1.86+j*3.341,y-w/2-.071,z+1.317),(2.32,.17,1.814),slits15)
        for j in range(6):
            m.rect((x+1.66+4.14*j,y-2.81,h+1.31),(1.33,2.354,2.65),airsteel15)
        m.rect((x+14.209,y,h+.319),(29.751,w+.743,.711),sand15)
        m.rect((x+12.94,y,h+2.322),(8.74,w*.83,3.523),airstone15)
        for t in (-1,1):
            m.rect((x+3.12,y+t*(w*.462),h+2.119),(.735,.705,4.221),airsteel15)
    for z in [32.418,32.934]:
        m.rect((187.322,170.122,z),(7.264,112.523,.277),airsteel15)
    for j in range(21):
        m.rect((187.12,116.01+j*5.418,33.064),(7.52,.309,.423),airstone15)
    place(m,'暖白色远楼 · 烟灰窗带与红色壁面',skyline15)
    for i in range(44):
        x=rhorizon.uniform(169,178);y=rhorizon.uniform(111,232)
        s=rhorizon.uniform(1.57,2.62)
        thicket(x,y,-.041,s,s,1.12*s)
neighbours15()
def rolling15():
    # Forest occupies a separate distance band and forms a continuous, irregular crown.
    r=rhorizon
    for band in range(2):
        m=Mesh()
        for j in range(170):
            y=j*3.457-137
            for k in range(24):
                x=212+4.61*k+band*71.34
                h= -1.43+(.5-.5*cos(pi*k/23))*(17.8+23*exp(-((y-155)/34)**2)+55.*exp(-((y-286)/89)**2)+34.*exp(-((y-7)/56)**2)+3.98*cos(y*.064)+3*sin(y*.101)+7*band)
                h+=.53*cos(x*.54-y*.35)+.671*sin(x*.153+y*.515)
                m.v.append((x,y,h))
                if k and j:
                    p=len(m.v)-1;m.poly((p-25,p-24,p,p-1),hillmat,True)
                if j>7 and k>=12 and (k+j+band)%2==0:
                    s=r.uniform(.706,1.129)
                    thicket(x+r.uniform(-1.516,1.516),y+r.uniform(-1.838,1.838),h-1.23,s*1.737,s*1.84,s)
        place(m,'远岭 · '+str(band+1),HILL)
    m=Mesh()
    def ridgeH15(x,y):return (4.51+24.52*exp(-((y+6)/25.66)**2)+2.618*cos(y*.12))*min(1.,max(0,(x-125)/45))
    for i in range(52):
        for k in range(36):
            x=123.34+i*1.61;y=-24.61+k*2.05
            m.v.append((x,y,ridgeH15(x,y)-1.7))
            p=len(m.v)-1
            if i and k:m.poly([p-37,p-1,p,p-36],hillmat,True)
    place(m,'南坡 · 林冠下地形',HILL)
    for j in range(588):
        x=r.uniform(125,203);y=r.uniform(-24,46)
        h=(4.51+24.52*exp(-((y+6)/25.66)**2)+2.618*cos(y*.12))*min(1.,(x-125)/45)
        sz=r.uniform(.864,1.43)
        thicket(x,y,h-2.78,sz*1.57,sz*1.49,sz*.97)
    for j in range(188):
        x=r.uniform(156,196);y=r.uniform(3,118)
        sz=r.uniform(1.211,1.94)
        thicket(x,y,-.24,sz*1.28,sz*1.24,sz*1.29)
rolling15()
# Project a warm sun into the procedural sky for the evening composition.
def glow15():
    shot=json.loads((ROOT/'lens15.json').read_text(encoding='utf8'))['Dusk']
    f,cx,cy=shot['lens']
    rt,up,d=map(V,shot['orientation'])
    direction=(d+rt*((1027-cx)/f)+up*((cy-57)/f)).normalized()
    keys14(sun,'rotation_euler',[lightdir14(x) for x in [(31,-58,89),(-18,44,64),(47,-29,83),direction]])
    keys14(sun.data,'angle',[radians(a) for a in [4.3,6.3,19.4,2.211]])
    nt=world.node_tree
    dist=node(nt,'ShaderNodeVectorMath',(-194,-349));dist.operation='DISTANCE'
    link(nt,skyco,'Generated',dist,0);dist.inputs[1].default_value=direction
    rr=node(nt,'ShaderNodeValToRGB',(27,-325));link(nt,dist,'Value',rr,0)
    rr.color_ramp.interpolation='EASE'
    for j,(u,c0) in enumerate([(0,(142,111,56,1)),(.0112,(108,85,42,1)),(.0128,(36,23,6.94,1)),(.033,(14,4.51,.694,1)),(.091,(3.48,1.142,.218,1)),(.198,(.927,.279,.053,1)),(.441,(0,0,0,1))]):
        el=rr.color_ramp.elements[j] if j<2 else rr.color_ramp.elements.new(u)
        el.position=u;el.color=c0
    mix=node(nt,'ShaderNodeMixRGB',(637,436));mix.blend_type='ADD'
    link(nt,main,0,mix,1);link(nt,rr,0,mix,2);link(nt,mix,0,mux,1)
    keys14(mix.inputs[0],'default_value',[0.,0.,0.,1.])
    for i,el in enumerate(day.color_ramp.elements):
        colr=col(['fafafa','c3daee','97bce0','5385c4'][i])
        keys14(el,'color',[colr,colr,col(['ffffff','d7e3e9','ccd6dc','bcc9d2'][i]),[(1.333,.656,.454,1),(1.79,.852,.42,1),(.482,.573,.777,1),(.26,.342,.44,1)][i]])
glow15()
