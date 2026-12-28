# Individual tapered boughs and clusters of pointed leaves. Linked meshes keep the scene editable.
rand=random.Random(70931)
barks=swatches('40  榕树树皮','615442 524c41 655b4c',rough=.87,bump=(5.2,.46,.096),stain=(1.4,'302c29'))
deepLeaf=swatches('41  榕树冠内','1e3c27 253e29 2c4b2b 28432d 1d3a2d',rough=.8,stain=(1.2,'142a24'),bump=(5,.38,.24))
leaves=swatches('42  榕树叶片','526e35 45622c 4d7333 315c35 6d8938 759447 587736 446d36',rough=.56,coat=.09)
laurel=swatches('43  海桐绿篱','557c29 608528 537124 729731 82a038 3c6321 69942a abc149',rough=.55,coat=.16)
for lm in leaves+laurel:
    sh=lm.node_tree.nodes.get('Principled BSDF')
    base=lm.diffuse_color
    sh.inputs['Emission Color'].default_value=base
    tween(sh.inputs['Emission Strength'],'default_value',.024,.16)
def leafblade(m,p,angle,length,w,tilt,mat,fold=.014):
    d=V((cos(angle)*cos(tilt),sin(angle)*cos(tilt),sin(tilt)))
    l=V((-sin(angle)*w,cos(angle)*w,0))
    tip=p+d*length
    ridge=p+d*.51*length+V((0,0,fold))
    c=p+d*length*.45
    m.patch((p,c-l,ridge),mat);m.patch((p,ridge,c+l),mat)
    m.patch((ridge,c-l,tip),mat);m.patch((ridge,tip,c+l),mat)
def perimeter(r,az,alt):
    return V((r[0]*cos(az)*cos(alt),r[1]*sin(az)*cos(alt),r[2]*sin(alt)))
def proto(j,shrub=False):
    m=Mesh();r=(1.05,.83,.57) if not shrub else (.566,.51,.54)
    for k in range(4 if not shrub else 4):
        a=tau*k/7+rand.uniform(-.38,.4)
        rad=rand.uniform(.26,.392) if not shrub else rand.uniform(.46,.57)
        pos=perimeter(r,a,rand.uniform(-.35,.55))*rand.uniform(.335,.65)
        m.ell(pos,tuple(i*rad*1.1 for i in r),rand.choice(deepLeaf),9,6,.285)
    for i in range(143 if not shrub else 112):
        a=rand.uniform(0,tau); an=rand.uniform(-.83,1.35); t=rand.uniform(.572,1.098)
        p=perimeter(r,a,an)*t
        l=rand.uniform(.095,.227) if not shrub else rand.uniform(.063,.14)
        for k in range(5):
            m0=rand.choice(laurel if shrub else leaves)
            leafblade(m,p,a+k*1.047,l,l*rand.uniform(.14,.31),rand.uniform(-.57,.89),m0,rand.uniform(0,.18)*l)
    return m
leafdata=[]
bushdata=[]
def spawn(meshes,modelgen,loc,size,phase,where,tag):
    if len(meshes)<6:
        obj=modelgen().make(tag+' 母簇 '+str(len(meshes)),where,False,origin=loc)
        meshes.append(obj.data)
    else:
        obj=bpy.data.objects.new(tag,rand.choice(meshes));where.objects.link(obj);obj.location=loc
    obj.scale=size
    obj.rotation_euler=(rand.uniform(-.15,.15),rand.uniform(-.143,.14),phase)
def stem(m,p,q,a,b,material):
    v=V(q)-V(p);direction=V((rand.uniform(-.08,.08),rand.uniform(-.1,.1),.011))*v.length
    c=V(p)+v*.495+direction
    m.cyl(p,c,a,material,9,(a+b)*.56)
    m.cyl(c,q,(a+b)*.557,material,8,b)
def tree(x,y,ht,r,seed,z0=.024,dense=False):
    sub=collection('榕冠 '+str(seed),GREEN)
    m=Mesh();p0=V((x,y,z0));h=ht
    p1=p0+V((-.038*r,.019*r,h*.176))
    p2=p0+V((-.012*r,.05*r,h*.34))
    origin=p0
    strength=.0178*h
    m.cyl(p0-V((0,0,.11)),p1,1.29*strength,barks[0],16,strength)
    m.cyl(p1,p2,strength,barks[1],13,.893*strength)
    # Buttress roots.
    for j in range(10):
        angle=j*tau/10
        start=p0+V((cos(angle)*strength*2.16,sin(angle)*strength*2.16,-.064))
        m.cyl(start,p0+V((0,0,.081*h)),.137*ht*.113,rand.choice(barks),7,.19*strength)
    for j in range(9 if dense else 7):
        az=tau*j/(9 if dense else 7)+rand.uniform(-.33,.29)
        v=V((cos(az),sin(az),0))
        spr=rand.uniform(.58,1.16)
        c=p2+V((0,0,rand.uniform(.11,.278)*h))+v*r*rand.uniform(.16,.41)
        stem(m,p2,c,strength*.645,strength*.361,rand.choice(barks))
        for k in range(4):
            turn=az+rand.uniform(-.83,.83)
            v2=V((cos(turn),sin(turn),0))
            rad=rand.uniform(.27,1.03)*spr
            t=.965-.247*rad+rand.uniform(-.065,.073)
            target=p0+v2*r*rad+V((0,0,h*t))
            branch=c+(target-c)*.55+v2*.059*h
            stem(m,c,branch,strength*.33,.122*strength,rand.choice(barks))
            stem(m,branch,target,.118*strength,.036*strength,barks[0])
            for k2 in range(5 if dense else 3):
                a=rand.uniform(0,tau)
                radius=rand.uniform(.14,.31)*r
                end=target+V((cos(a)*radius,sin(a)*radius,rand.uniform(-.09,.058)*ht))
                m.cyl(branch,end,.105*strength,barks[0],6,.014)
                size=.239*r*rand.uniform(.68,1.256)
                spawn(leafdata,lambda:proto(0),end,(size,size*rand.uniform(.83,1.17),size*rand.uniform(.77,1.06)),a,sub,'榕叶')
    m.make('分枝与根系',sub,False)
