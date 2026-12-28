# Two ridges covered with small, linked evergreen branch crowns.
rf=random.Random(41612)
def fm(k,c,shadow,scale,haze):
    m=solid('44  春林 '+str(k+1),c,.83,bump=(10,.43,.106),stain=(scale,shadow))
    nd=m.node_tree.nodes.get('Principled BSDF')
    nd.inputs['Emission Color'].default_value=(.139,.21,.29,1)
    tween(nd.inputs['Emission Strength'],'default_value',.019*haze,.084*haze)
    return m
hillmat=fm(0,'405d36','182a23',.33,.58)
crown=[fm(k+1,c,'253627',2.44,.8)for k,c in enumerate(['345735','425d2e','3d6231','496938','4e6634','668148','576933','4c772f'])]
twigs=[fm(k+10,c,'2e4f2d',2.78,.87)for k,c in enumerate(['63844a','466c41','749044','647c3c','446a39','839545','507242','4d6e33'])]
trunks=[fm(23,'504b3e','293326',1.17,.67),fm(24,'37372e','2b2726',1.3,.7)]
def skyline(x):
    return (29.4+21.08*exp(-((x+39)/72.)**2)+13.6*exp(-((x-163)/53.)**2)+34*exp(-((x+228)/75)**2)+
           1.7*sin(x*.012)+1.56*cos(x*.047)+.51*sin(x*.21)+.48*cos(x*.407)+.65)
def rh(x,y):
    q=min(1.,max(0,(y-43)/126))
    return -.58+(skyline(x)-.63)*q**1.14+q*(.77*sin(x*.145+y*.123)+1.4*sin(.031*x-.092*y)+.97*cos(x*.133+y*.038))
m=Mesh();row=144
for iy in range(41):
    y=41+iy*3.25
    for ix in range(row):
        x=-276+3.85*ix
        m.v.append((x,y,rh(x,y)))
for iy in range(40):
    for ix in range(row-1):
        i=iy*row+ix
        m.poly((i,i+1,i+row+1,i+row),hillmat,True)
lib=[];counts=0
def treelet(j):
    m=Mesh()
    cb=rf.choice(crown[:6]);cl=rf.choice(twigs)
    radius=rf.uniform(1.86,2.52);height=rf.uniform(4.96,7.12)
    trunk=rf.choice(trunks)
    leaning=V((rf.uniform(-.63,.64),rf.uniform(-.54,.54),0))
    base=V((0,0,-2.25));tip=leaning+V((0,0,height*.89));mid=V((0,0,height*.475))
    m.cyl(base,mid,.188,trunk,6,.117)
    m.cyl(mid,tip,.129,trunk,6,.045)
    for k in range(21):
        a=k*2.399;rr=radius*rf.uniform(.48,1.04)*(1-k*.013)
        v=V((cos(a),sin(a),0));vp=V((-sin(a),cos(a),0))
        xyz=v*rr+V((0,0,height*(.63+.018*k)+rf.uniform(-.5,.5)))+leaning*.78
        size=rf.uniform(.614,1.035)
        if k%2==0:m.cyl(mid+V((0,0,k*.061)),xyz,.058,trunk,5,.023)
        if k%3!=2:
            mv=cb if rf.random()<.62 else rf.choice(crown)
            m.ell(xyz-v*.38,(size*1.18,size*1.213,size*.812),mv,7,4,.41)
        for h in range(5):
            az=rf.uniform(-pi,pi)
            uu=cos(az);vv=sin(az)
            pos=xyz+size*V((uu,vv,rf.uniform(-.58,.61)))
            r=rf.uniform(.37,.66)*size
            mt=cb if h%2==0 else rf.choice(crown)
            # Irregular tufts with many non-convex, split planes.
            for twig in range(8):
                v0=rf.uniform(.267,1.09)
                e=V((r*cos(az),r*sin(az),r*rf.uniform(.1,1.26)))*v0
                p=pos+e*.3
                az+=tau/8+rf.uniform(-.13,.13)
                v1=V((r*cos(az),r*sin(az),r*rf.uniform(-.425,1.14)))
                a0=cl if twig%3==0 else (mt if twig%3==1 else rf.choice(twigs))
                m.patch((p-e*.71,pos+e*1.24,pos+v1*1.19),a0)
                m.patch((p-e*.31,pos+v1,p+V((.081,.071,r*1.38))),mt)
    return m
for k in range(18):lib.append(treelet(k))
def thicket(x,y,z,sx,sy,sz):
    global counts
    if counts<len(lib):
        o=lib[counts].make('乔木群 '+str(counts+1),HILL,False,origin=(x,y,z))
        lib[counts]=o.data
    else:
        o=bpy.data.objects.new('郁闭林',rf.choice(lib))
        o.location=(x,y,z);HILL.objects.link(o)
    o.rotation_euler[2]=rf.uniform(0,tau)
    o.scale=(sx,sy,sz);counts+=1
