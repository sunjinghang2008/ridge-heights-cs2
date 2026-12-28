# Steel arches and standing seams. Repeated narrow corrugations follow the radius.
grate15=solid('扬声器 · 石墨黑冲孔铝板','25252c',.53,.18,bump=(80,.24,.017))
rimdark15=solid('扬声器 · 炭黑','11131a',.61,.06)
rodrust15=solid('撑杆 · 烟灰钢','887f79',.49,.28)
cable15=solid('钢丝绳 · 深灰','48494c',.46,.47)
ring15=solid('文字 · 红色烤漆','9d2723',.43,.23,coat=.16)
def arc15(x,t,z=0):
    # Each half has a different radius, with a shared horizontal tangent.
    if t<=.35:
        q=1-t/.35
        return (x,4.51-(6.512+.16*z)*q,13.411-1.355*q*q+z)
    a=(t-.35)*2.26154
    return (x,4.51+(10.51+z)*sin(a),6.42+(6.991+z)*cos(a))
def canopy15():
    roof=Mesh();rib=Mesh();post=Mesh();node=Mesh();br=Mesh()
    for j in range(37):
        t=j/37;b=(j+1)/37
        p,q=arc15(0,t),arc15(0,b)
        prism(roof,p,q,78.64,.129,skin15)
        for i in range(307):
            x=-39.14+.256*i
            flatspan(rib,arc15(x,t,-.141),arc15(x,b,-.141),.074,.067,shade15)
            if i%2==0:flatspan(rib,arc15(x,t,.007),arc15(x,b,.007),.047,.043,beam15)
    for j in range(15):
        a=j/14
        flatspan(roof,arc15(-39.141,a,-.216),arc15(39.141,a,-.216),.114,.168,truss15)
    # Outer fascia is an open triangular truss, including the thin rain gutter.
    for y,z,r in [(-1.981,11.854,.082),(-1.93,11.157,.073),(-1.179,11.41,.084)]:
        tube(post,(-39.189,y,z),(39.189,y,z),r,truss15,12)
    cub(roof,-39.332,39.332,-2.052,-1.926,11.912,12.102,beam15)
    cub(roof,-39.315,39.315,-2.077,-1.961,12.093,12.116,post15)
    for i in range(72):
        l=-39+i*78/72;r=l+78/72
        w=(l+r)/2
        for x in [l,r]:
            tube(post,(x,-1.98,11.854),(w,-1.93,11.16),.035,truss15)
            tube(post,(x,-1.98,11.854),(w,-1.18,11.41),.028,truss15)
        tube(post,(w,-1.18,11.41),(w,-1.93,11.157),.046,truss15)
        if i%6==0:tube(post,(l,-1.98,11.854),(l,-1.93,11.157),.058,truss15)
    for i in range(13):
        x=-39+i*6.5
        for j in range(24):
            a=j/24;b=(j+1)/24
            for dx,z in ((-.249,-.33),(.249,-.33),(0,-1.001)):
                tube(post,arc15(x+dx,a,z),arc15(x+dx,b,z),.079 if dx else .103,truss15,12)
            if j%2==0:
                for dx in (-.249,.249):
                    for k in [j,j+2]:
                        tube(post,arc15(x+dx,k/24,-.33),arc15(x,b,-1.00),.0347,truss15)
                tube(post,arc15(x-.249,a,-.33),arc15(x+.249,a,-.33),.048,truss15)
                tube(post,arc15(x-.249,a,-.33),arc15(x+.249,(j+2)/24,-.33),.035,rodrust15)
            if j%4==1:
                tube(node,arc15(x,a-.0056,-1.001),arc15(x,a+.0056,-1.001),.121,lk15,12)
        tube(post,(x,14.592,6.004),(x,14.592,7.801),.231,truss15,16)
        for d in (-.25,.25):
            tube(post,(x,14.592,6.27),arc15(x+d,.918,-.338),.116,truss15,12)
        cub(node,x-.33,x+.33,14.17,15,5.78,6.301,sidewall15)
        cub(node,x-.295,x+.295,14.258,14.962,6.301,6.36,lk15)
        for d in [-.236,.236]:
            for r in [-.277,.277]:tube(node,(x+d,14.61+r,6.29),(x+d,14.61+r,6.417),.032,metal15,6)
        if i<12:
            for a,b in [(.065,.343),(.344,.646),(.647,.871)]:
                for l,r in [(x+.253,x+6.252),(x+6.252,x+.253)]:
                    tube(br,arc15(l,a,-.405),arc15(r,b,-.405),.033 if i%3==0 else .023,truss15)
    # Rear vertical baffles break up the light under the eaves.
    for s in [-1,1]:
        for i in range(153):
            x=s*(10.344+.1859*i)
            br.rect((x,14.336,7.882),(.064,.171,1.59),truss15,M.Rotation(.325,3,'Z'))
        for z in (7.408,8.322):tube(br,(s*10.34,14.433,z),(s*38.92,14.433,z),.048,rodrust15)
    for m,n in [(roof,'曲面压型板与檐沟'),(rib,'分片铝板竖肋'),(post,'十三榀弧桁架和前檐'),(br,'屋面交叉斜撑与后挡板'),(node,'节点套筒和柱脚')]:place(m,n,TRO,t15)
canopy15()
def array15():
    m=Mesh();l=Mesh();f=Mesh()
    for x in [-31.628,-14.537,14.537,31.628]:
        y=3.48
        for d in [-.305,.305]:
            for e in [-.161,.161]:tube(m,(x+d,y+e,10.75),(x+d,y+e,13.26),.021,cable15)
            tube(m,(x+d,y+.316,10.752),(x+d,y+.321,12.139),.035,rimdark15)
        m.rect((x,y,10.803),(.91,.576,.125),rimdark15)
        p=V((x,y,10.741))
        for j in range(9):
            a=.019+.0108*j*j;R=M.Rotation(a,3,'X')
            loc=p+R@V((0,0,-.127))
            m.rect(loc,(.843,.525,.243),rimdark15,R)
            m.rect(loc+R@V((0,-.267,0)),(.786,.024,.194),grate15,R)
            for d in [-.431,.431]:
                m.rect(loc+R@V((d,.021,0)),(.028,.293,.116),grate15,R)
                m.rect(loc+R@V((d*1.021,.021,0)),(.017,.067,.062),lk15,R)
            p+=R@V((0,0,-.254))
    for i in range(12):
        x=-35.75+6.5*i
        for y,z in [(1.44,12.412),(8.72,11.992)]:
            tube(l,(x,y,z-.315),(x,y,z+.843),.025,rodrust15)
            l.cyl((x,y,z-.489),(x,y,z-.246),.204,truss15,14,.071)
            l.cyl((x,y,z-.512),(x,y,z-.479),.172,lamp15,14)
            if y>5:light(t15,(x,y,z-.57),338,3.81,'ffefda',9)
            else:light(t15,(x,y,z-.558),619,4.72,'ffe5c7',33)
        if i%2==0:
            R=M.Rotation(.667,3,'X')
            for d in (-.391,.391):
                tube(l,(x+d,-1.512,11.624),(x+d,-1.547,10.951),.025,slat15)
                c=V((x+d,-1.643,10.856))
                l.rect(c,(.664,.144,.396),grey15,R)
                l.rect(c+R@V((0,-.082,0)),(.593,.03,.347),lamp15,R)
    global ox,oy
    ox=oy=0
    stand15=words15['stand']
    for e,words in [(-1,stand15['left'][::-1]),(1,stand15['right'])]:
        for i,s in enumerate(words):
            x=(13.74+4.76*i)*e
            if not s.strip():continue
            # Shallow raised enamel letters suspended just ahead of each rear arch.
            for d in (-.487,.487):
                tube(f,(x+d,11.886,7.337),(x+d,11.886,10.543),.032,post15)
            for z in [7.58,9.23]:tube(f,(x-.583,11.854,z),(x+.583,11.854,z),.031,post15)
            # White backing plus a dark red calligraphic face as in the frontal photograph.
            for y,size,mat in [(11.696,2.364,sidewall15),(11.598,2.097,ring15)]:
                text_relief(s,[t15@V((x,y,8.42))],size,t15.to_3x3()@M.Rotation(pi/2,3,'X'),mat,TLSOUND,.021,.003,'看台吊字','STXINGKA')
    for m,n in [(m,'曲面线阵音箱与吊索'),(l,'金属吊灯和场地投光灯'),(f,'吊字背架')]:place(m,n,TLSOUND,t15)
array15()
# Diffuse bounced daylight from the pale steps, separate from the roof luminaires.
for i in [-29,-10.5,10.5,29]:
    a=t15@V((i,-2.67,3.825));b=t15@V((i,4.91,11.836))
    o=lamp('看台漫反射 · 柔光',a,55,'fff4e9','AREA',(16.3,7.68),b,day=523)
    o.data.specular_factor=.042




def bunting15():
    # Low banners below the rails, with a stitched edge and eyelet tie at each corner.
    m=Mesh()
    bannerred=solid('运动会 · 绛红布幅','be1921',.79,stain=(1.4,'991723'),bump=(77,.14,.003))
    bannergold=solid('运动会 · 金黄布字','ffdc69',.61,emit=('ffe49f',.14,.094))
    for x,s in [(-26.07,words15['stand']['bannerL']),(26.07,words15['stand']['bannerR'])]:
        h=.749;n=110;w=24.36
        def pos(t,j):return (x+w*(t-.5),-.722-.012*cos(121*t)-.009*sin(79*t+.31*j),h+j*.391-.047*sin(t*pi)**2+.006*cos(t*31))
        for j in range(n):
            a=j/n;b=(j+1)/n
            m.patch((pos(a,-1),pos(b,-1),pos(b,1),pos(a,1)),bannerred)
            for v in (-.973,.973):
                tube(m,pos(a,v),pos(b,v),.0073,paint15,5)
        for t in (0,1):
            for v in (-.89,.89):
                p=V(pos(t,v))
                tube(m,p,p+V((0,-.021,0)),.032,anchor15,8)
                tube(m,p,p+V((.39*(2*t-1),.151,0)),.008,slat15,6)
        text_relief(s,[t15@V((x+(j-(len(s)-1)*.5)*w/(len(s)+.83),-.754,h-.037)) for j in range(len(s))],.773,t15.to_3x3()@M.Rotation(pi/2,3,'X'),bannergold,TLSOUND,.003,.0007,'看台横幅','simhei')
    place(m,'立墙下沿 · 绛红布幅与压边',TLSOUND,t15)
bunting15()
