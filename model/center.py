runfile('sportsmat')
# Local elevation of the stacked stone apron. Vertical and horizontal wires
# are separate from the inset dark aggregate so highlights survive at grazing angles.
def bank15():
    cladding,wiregrid,openings,misc,hand=Mesh(),Mesh(),Mesh(),Mesh(),Mesh()
    # End references are aesthetic insets with a closed shadow box behind them.
    gaps=[(-.12,9.7,3.05),(24.19,26.17,5.32),(40.94,44.62,7.93),(51.81,60.24,5.31),(83.53,85.8,7.99),(94.32,96.86,5.16)]
    niches=[(19.63,22.1,5.42),(89.06,91.12,10.82)]
    left=-14.3;right=97.175
    breaks=sorted(set([left,0,30,60,90,right]+[v for l,r,h in gaps+niches for v in (l,r)]))
    for k,(a,b) in enumerate(zip(breaks,breaks[1:])):
        mid=(a+b)/2;floor=max([z for l,r,z in gaps if l<mid<r]+[0])
        garden=[z for l,r,z in niches if l<mid<r];ceiling=garden[0] if garden else None
        def height(x):return ceiling if ceiling else min(14.205,wallH(x))-.013
        edge=height(b)
        if not garden:
            divider(hand,(a,.186,height(a)),(b,.186,edge),1.247,.119,1.432,post15,1)
        else:
            divider(hand,(a,.94,wallH(a)),(b,.94,wallH(b)),1.247,.119,1.432,post15,1)
            cub(misc,a,b,.68,1.01,height(a)-.04,wallH(b),slat15)
            for j in range(27):
                h=r15.uniform(.27,.74);x=r15.uniform(a,b)
                misc.ell((x,r15.uniform(.03,.56),height(a)+.32*h),(.145,.182,h*.58),r15.choice(roofplant),5,3,.156)
        for band in range(6):
            z0=max(floor,2.698*band);z1=min(edge,2.698*(band+1))
            if z1<=z0+.005:continue
            # The exposed basket face inclines with the terrain. Each course has a folded cap.
            y=.049*band
            N=max(1,round((b-a)/1.398));s=(b-a)/N
            def top(x):return min(height(x),z1)
            for i in range(N):
                u=a+s*i;v=a+s*(i+1);zu=top(u);zv=top(v)
                if zv<=z0+.001:continue
                if zu<z0:u+=(z0-zu)/(zv-zu)*(v-u);zu=z0
                mt=r15.choice(gabions)
                A=(u,y,z0);B=(v,y,z0);C=(v,y,zv);D=(u,y,zu)
                cladding.patch([A,B,C,D],mt);cladding.patch([D,C,(v,1.28,zv),(u,1.28,zu)],mt)
                for x,t in [(u,zu),(v,zv)]:
                    if t<z0+.005:continue
                    cladding.patch([(x,y,z0),(x,y,t),(x,1.25,t),(x,1.25,z0)],mt)
                    wiregrid.rect((x,y-.004,(z0+t)*.5),(.012,.024,t-z0),wire)
                n=max(1,int((v-u)*7))
                for j in range(1,n):
                    x=u+(v-u)*j/n;t=top(x)
                    if t>z0+.01:wiregrid.rect((x,y-.012,(z0+t)/2),(.0054,.011,t-z0),wire)
                if (i+band)%2==0 and zv-z0>.8:
                    for h in (.52,1.83):
                        if min(zu,zv)>z0+h:
                            wiregrid.rect(((u+v)/2,y-.016,z0+h),(.091,.045,.051),slat15)
            for j in range(1,int((z1-z0)/.132)+1):
                z=z0+j*.132;l=a
                if z>height(a):l=a+(z-height(a))/(height(b)-height(a))*(b-a)
                if b-l>.002:wiregrid.rect(((b+l)/2,y-.011,z),(b-l,.013,.014 if j%7==0 else .005),wire)
            if 2.698*(band+1)<=edge+.0001:
                x=a if z1<=height(a) else max(a,(z1-H1+.013)*30/rise)
                cub(misc,x,b,y-.073,y+.414,z1-.062,z1+.062,anchor15)
                cub(misc,x,b,y-.088,y+.104,z1+.003,z1+.046,rail15)
        prism(misc,(a,.21,height(a)+.012),(b,.21,edge+.012),.441,.097,slat15)
        prism(misc,(a,.70,wallH(a)),(b,.70,wallH(b)),.953,.27,low15)
        # Top path and deep backing
        prism(cladding,(a,2.41,wallH(a)),(b,2.41,wallH(b)),3.27,.19,terra15)
        cub(cladding,a,b,1.29,4.45,-.1,min(wallH(a),wallH(b))-.06,slit)
        for s in range(int((b-a)/.59)):
            x=a+s*.59;misc.rect((x,2.4,wallH(x)+.0045),(.009,3.27,.008),slat15)
    # Recessed frames. The shadows behind the angled reveals are closed surfaces.
    for j,(a,b,h) in enumerate(gaps):
        g=(a+b)*.5
        cub(openings,a,b,-.09,1.34,h-.183,h+.01,slat15)
        for x,t in ((a,1),(b,-1)):
            px=x+.61*t if j in (1,2,3,4,5) else x
            flatspan(openings,(x,.69,.004),(px,.69,h),1.249,.126,slat15)
        step=(b-a)/max(2,round((b-a)/1.02))
        n=round((b-a)/step)
        for p in range(n):
            x=a+(p+.5)*step
            openings.rect((x,1.19,h*.485),(step-.012,.109,h*.965),screen15 if p%3 else cold[2])
            openings.rect((x-step*.5,1.081,h*.493),(.052,.101,h*.986),post15)
        cub(openings,a,b,1.011,1.161,2.318,2.415,frame)
        cub(openings,a+.33,b-.33,.43,.57,h-.21,h-.17,strip)
        if j in (0,3):
            for x in [a+.79,b-1.11]:
                openings.rect((x,.95,1.77),(.648,.114,3.54),low15)
                for u in range(6):openings.rect((x-.25+u*.1,.886,1.77),(.024,.032,3.54),slat15)
            light(s15,(g,.31,h-.29),304,4.27,d=34)
        if j!=2:divider(hand,(a+.31,-.217,.019),(b-.32,-.217,.019),1.084,.135,1.43,post15,0)
    for x in (20.24,23.05,43.14,73.82,76.13,78.45):
        openings.rect((x,-.064,1.047),(1.14,.145,2.094),low15)
        openings.rect((x,-.151,1.161),(1.035,.052,1.707),blue13)
        for j in range(6):
            openings.rect((x-.058,-.185,1.595-.121*j),(.646+.154*cos(j),.014,.037),beam15)
        openings.rect((x,-.186,.674),(.813,.015,.291),cold[1])
    for x in (17.93,23.72,49.8,67.32,80.31):
        divider(hand,(x-1.67,-.528,.018),(x+1.67,-.528,.018),1.091,.163,1.64,post15,0)
    for m,n,c in [(cladding,'褐灰片石 · 逐层退台',SPW),(wiregrid,'石笼 · 分仓角码与锌网',SPW),(openings,'凹口铝框、百叶与展板',SPW),(misc,'曲面压条与雨水滴边',SPW),(hand,'上沿拉丝扶手与立杆',SPT)]:newpiece15(m,n,c,s15)
    sign(words15['gym'],(21.34,-.133,3.681),1.018,s15,gilt,SPT)
bank15()
def flight15(j):
    x=j*30.;z=H1+rise*j;l=(18.52,25.5,30.98)[j]
    m=Mesh();wall=Mesh();r=Mesh()
    t=(36,50,68)[j];n=(3,4,5)[j];step=z/t
    caps=(3.55,3.45,3.428)[j];gap=.483;exitd=.977
    run=(l-caps-exitd-gap*(n-1))/t
    points=[(x,z),(x+caps,z)]
    for k in range(n):
        total=round((k+1)*t/n)-round(k*t/n)
        a,fz=points[-1];points.append((a+run*total,fz-step*total))
        if k!=n-1: points.append((a+run*total+gap,fz-step*total))
    points.append((x+l,0))
    for a1,a2 in zip(points,points[1:]):
        a,h=a1;b,u=a2
        prism(m,(a,-1.667,h-.059),(b,-1.667,u-.059),3.351,.328,slat15)
        count=max(1,round((h-u)/step))
        for tt in range(count):
            xx=a+(b-a)*tt/count;d=(b-a)/count;z0=h+(u-h)*(tt+.29)/count
            cub(m,xx,xx+d+.005,-3.279,-.01,z0-.24,z0,low15)
            cub(m,xx+d-.04,xx+d,-3.278,-.095,z0,z0+.011,anchor15)
        for y in [-3.366,-.041]:
            prism(wall,(a,y,h+1.245),(b,y,u+1.245),.181,1.864,low15)
            prism(wall,(a,y,h+1.272),(b,y,u+1.272),.211,.055,beam15)
            prism(wall,(a,y,h-.504),(b,y,u-.504),.197,.07,slat15)
            if b-a<.684:
                wall.rect(((a+b)/2,y-.017,h+.29),(b-a-.074,.205,1.819),slat15)
                for st in (.196,.286):
                    r.rect((a+st,y-.128,h+.34),(.046,.049,1.862),rail15)
                    for zz in (-.35,1.06):r.cyl((a+st,y-.152,h+zz),(a+st,y-.192,h+zz),.029,low15,8)
            else:
                for jx in range(1,max(1,round((b-a)/1.27))):
                    x2=a+(b-a)*jx/max(1,round((b-a)/1.27))
                    wall.rect((x2,y-.093,h+.322+(u-h)*(x2-a)/(b-a)),(.008,.006,1.746),post15)
            yy=y+(.17 if y<-2 else -.17)
            tube(r,(a,yy,h+.941),(b,yy,u+.941),.028)
            for jx in range(max(1,round((b-a)/1.34))):
                p=jx/max(1,round((b-a)/1.34));xx=a+(b-a)*p;v=h+(u-h)*p
                tube(r,(xx,y,v+.845),(xx,yy,v+.938),.016,rail15)
    cub(wall,x-.011,x+.147,-3.431,-.065,z-.609,z+1.246,low15)
    cub(m,x,x+3.55,-.16,1.46,z-.302,z,terra15)
    divider(r,(x+.09,-3.33,z),(x+.09,.046,z),1.248,.151,1.57,post15,0)
    for el,nm in ((wall,'象牙灰实腹栏板与拼缝'),(m,'台阶与悬挑底板'),(r,'内扶手、隔片和螺栓')):
        newpiece15(el,'第'+str(j+1)+'段 · '+nm,SPS,s15)
for j in range(3):flight15(j)



# Bending edge with a second, close-spaced row of deep fins on the track side.
folded15=solid('弯坡 · 钢蓝灰锌片','43505e',.34,.55,coat=.21)
slabs15=swatches('斜坡 · 麻石地砖','a3a2a1 969799 9e9d9c a8a7a6 a5a3a2 999998 8c8d8f',rough=.71,bump=(33,.23,.007))
def curve15():
    m=Mesh();m2=Mesh();st=Mesh();r=Mesh()
    def pt(a,b,z):
        rad=52.49+b-1.06*min(1.,max(0,(a-.12)/.825))
        return (46.+rad*cos(a),172.+rad*sin(a),z)
    def grade(t):return wallH(-14.3)*max(0,1-t/1.314)**1.11
    def inner(a):return .004+max(0,min(1,a*1.57))*-.97
    def face(a):return min(1.,max(0,(a-.38)/.326))
    for j in range(140):
        t=j*.00936;q=t+.00936
        za=grade(t);zb=grade(q)
        ya=inner(t);yb=inner(q)
        m.patch([pt(t,ya,za),pt(t,ya+4.26,za),pt(q,yb+4.26,zb),pt(q,yb,zb)],slat15)
        for k in range(21):
            u=ya+4.26*k/21;v=yb+4.26*k/21
            m.patch([pt(t,u,za+.009),pt(t,u+.201,za+.009),pt(q-.000069,v+.201,zb+.009),pt(q-.000069,v,zb+.009)],r15.choice(slabs15))
        if t>.371:
            def ret(w):
                return 4.66+min(1.,(w-.371)/.336)*1.72
            m.patch([pt(t,ya+4.261,.005),pt(t,ya+ret(t),.005),pt(q,yb+ret(q),.005),pt(q,yb+4.261,.005)],low15)
            for hh in (.126,1.067):
                tube(r,pt(t,ya+ret(t),hh),pt(q,yb+ret(q),hh),.023,rail15)
            if not j%3:tube(r,pt(t,ya+ret(t),.009),pt(t,ya+ret(t),1.067),.021,post15)
        prism(m2,pt(t,ya,za),pt(q,yb,zb),.19,.119,slat15)
        if j%2==0:m.patch([pt(t,ya,za+.002),pt(t,ya+4.26,za+.002),pt(t+.00036,ya+4.26,za+.002),pt(t+.00036,ya,za+.002)],slat15)
        for off in (0,4.26):
            a=ya+off;b=yb+off
            if off>0:m.patch([pt(t,a,za),pt(t,a,-.04),pt(q,b,-.04),pt(q,b,zb)],low15)
            else:
                m.patch([pt(t,a,-.02),pt(t,a,za),pt(q,b,zb),pt(q,b,-.02)],r15.choice(gabions))
                for rr in range(4):
                    w=rr*.25
                    tube(m2,pt(t+(q-t)*w,a-.013,-.01),pt(t+(q-t)*w,a-.013,za+w*(zb-za)),.0045,wire,5)
                for g in range(1,int(zb/.14)+1):
                    tube(m2,pt(t,a-.016,.14*g),pt(q,b-.016,.14*g),.005,wire,5)
                if zb>2.698:
                    m.patch([pt(t,a-.052,2.616),pt(t,a-.052,2.767),pt(q,b-.052,2.767),pt(q,b-.052,2.616)],rail15)
            v1=.28*face(t) if not off else 0.;v2=.28*face(q) if not off else 0.
            # The field-side edge is made of narrow bent fins. The outside edge is stainless post and thin tension wires.
            for h,ra in ([(1.251,.034),(.104,.019),(.668,.006)] if off else [(.984,.018),(.111,.024),(.246,.015)]):
                tube(r,pt(t,a+v1*h/1.25,za+h),pt(q,b+v2*h/1.25,zb+h),ra,rail15 if off else folded15)
            n=1 if off else 5
            for e in range(n):
                u=t+e*(q-t)/n;vv=grade(u)
                d=inner(u)+off
                ht=1.237
                A=pt(u,d,vv);B=pt(u,d+(.28*face(u) if off==0 else 0),vv+ht)
                if off:
                    if j%3==0:
                        tube(r,A,B,.021,rail15)
                        tube(r,A,(A[0],A[1],vv+.121),.033,anchor15)
                        r.rect((A[0],A[1],A[2]+.022),(.093,.093,.044),post15)
                else:
                    C=pt(u+.000937,inner(u+.000937),grade(u+.000937)+.085)
                    D=pt(u+.000416,inner(u+.000416)+(.28*face(u) if not off else 0),vv+ht+.012)
                    tube(r,A,B,.0116,folded15,7);tube(r,B,D,.0116,folded15,7);tube(r,D,C,.0116,folded15,7)
                    if e==0 and j%3==0:
                        flatspan(r,A,B,.027,.064,anchor15)
                        r.rect((A[0],A[1],A[2]+.021),(.122,.156,.048),anchor15)
    u=140*.00936
    for b,ht in [(4.26,1.251),(6.38,1.067),(0,.984)]:
        A=pt(u,inner(u)+b,.003);B=pt(u,inner(u)+b,ht+.019)
        tube(r,A,B,.027,rail15,10);tube(r,A,pt(u,inner(u)+b,.106),.054,anchor15)
        r.rect((A[0],A[1],.028),(.127,.152,.054),anchor15)
    place(m,'弯道 · 灰褐石笼墙与铺地',SPW)
    place(m2,'曲墙 · 银灰转角线与石笼',SPW)
    place(r,'坡顶 · 倾斜竖片、圆扶手和细护栏',SPT)
curve15()
runfile('roof15')
