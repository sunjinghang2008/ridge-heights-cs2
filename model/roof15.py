# Alternating zinc-framed roof gardens and outdoor courts. Inset aluminum
# panels, mechanical plant, hoop frames, railings and planting are all meshes.
def draw_board(g,x,y,z,s):
    # Basket, anchored on a plinth with rear braces and transparent backboard
    g.rect((x+s*.31,y,z+.23),(1.431,1.117,.456),coal15)
    g.rect((x+s*.31,y,z+.102),(1.51,1.183,.162),slit)
    flatspan(g,(x+s*.29,y,z+.327),(x+s*.597,y,z+2.98),.136,.174,coal15)
    for sideY in (-.361,.361):
        flatspan(g,(x-.38*s,y+sideY,z+.432),(x+.58*s,y,z+2.655),.058,.056,coal15)
        flatspan(g,(x+.607*s,y,z+2.593),(x+1.51*s,y+.92*sideY,z+3.41),.045,.042,coal15)
    g.rect((x+1.022*s,y,z+2.968),(1.053,.153,.142),coal15)
    xb=x+s*1.53;zo=z+3.44
    g.rect((xb,y,zo),(.022,1.85,1.136),glassback)
    for d in [-1,1]:
        g.rect((xb,y+d*.923,zo),(.049,.051,1.194),coal15)
        g.rect((xb,y,zo+d*.575),(.047,1.885,.051),coal15)
        g.rect((xb+.02*s,y+.305*d,z+3.321),(.019,.033,.473),net15)
        g.rect((xb+.02*s,y,z+3.321+.218*d),(.022,.611,.033),net15)
    g.rect((xb+.074*s,y,z+3.035),(.163,.178,.106),rim15)
    xr=xb+.353*s
    for i in range(24):
        p=i*tau/24;q=(i+1)*tau/24
        def point(t,r,h):return (xr+r*cos(t),y+r*sin(t),z+h)
        tube(g,point(p,.23,3.055),point(q,.23,3.055),.017,rim15)
        if i%2:continue
        for r,r2,h1,h2 in ((.23,.173,3.055,2.817),(.173,.128,2.817,2.641)):
            for j in [-1,1]:
                tube(g,point(p,r,h1),point(p+j*.318,r2,h2),.0049,net15,5)
def courtbench(g,x,y,z,sg,mt):
    g.rect((x,y,z+.284),(2.91,.242,.101),anchor15)
    for t in [-1,1]:g.rect((x+t*1.16,y,z+.153),(.109,.433,.306),anchor15)
    for i in range(5):
        u=x+(i-2)*.572
        g.rect((u,y-.036*sg,z+.39),(.484,.438,.117),mt)
        g.rect((u,y+.169*sg,z+.549),(.482,.069,.366),mt,M.Rotation(-sg*.151,3,'X'))
def court15(c,k,first):
    # X 0..26.66, Y 0..14.39, oriented in the building, backstop on each end
    L=26.66;D=14.39;R=L/2;C=D/2
    b=Mesh();p=Mesh();g=Mesh();f=Mesh();n=Mesh()
    mt=floorgreen if k in (0,2) else floorblue
    cub(b,0,L,0,D,-.085,.0,cool15)
    for s in (1,-1):
        x0=R+(R-1.1)*s;dx=-s
        draw_board(g,x0-dx*.58,C,.038,dx)
        b.rect((x0+dx*2.29,C,.0031),(4.64,4.24,.007),mt)
        for t in [-1,1]:
            b.rect((x0+dx*2.29,C+2.142*t,.009),(4.64,.057,.013),white15)
            b.rect((R,t*(C-.531)+C,.01),(L-2.17,.054,.015),white15)
        b.rect((x0,C,.012),(.051,D-1.02,.011),white15)
        b.rect((x0+dx*4.61,C,.013),(.049,4.34,.013),white15)
        ring_on(b,x0+dx*4.61,C,.024,1.623,.043,white15,47)
        ring_on(b,x0+dx*1.147,C,.023,5.773,.059,white15,57,-1.53+(0 if dx==1 else pi),1.53+(0 if dx==1 else pi))
        for y in [1.36,D-1.36]:
            b.rect((x0+dx*.674,y,.022),(1.287,.052,.014),white15)
        for j in range(2):
            a=.185+j*(D-3.349)
            for i in range(12):
                b.rect((x0-dx*.577,a+.169+i*.226,.018),(.81,.042,.018),white15,M.Rotation(s*(.5 if j==0 else -.5),3,'Z'))
    ring_on(b,R,C,.016,1.712,1.712,mt,63);ring_on(b,R,C,.019,1.725,.059,white15,63)
    b.rect((R,C,.017),(.063,D-1.061,.01),white15)
    # Posts, kick rails and lateral panels
    for x in (0,L):
        for j in range(7):
            p.rect((x,j*D/6,3.262),(.084,.087,6.52),post15)
        for z in (.28,2.54,4.46,6.21):
            p.rect((x,C,z),(.067,D,.063),post15)
        rh=C
        for a in [.436,C+.309]:
            tube(p,(x,a,.21),(x,a+6.277,5.943),.084,post15,10)
            for y,z in [(a,.21),(a+6.277,5.943)]:
                tube(p,(x-.21,y,z),(x+.21,y,z),.19,beam15,14)
                tube(p,(x-.25,y,z),(x+.25,y,z),.079,anchor15,11)
        screenwire(n,(x,.056,.126),(x,D-.056,.126),6.192,.074 if k==0 and first else .131,.008 if k==0 and first else .0055)
    sg=-1 if k in (0,2) else 1
    yy=0 if sg==-1 else D
    yout=D-yy
    for y in [0,D]:
        for i in range(13):
            xx=i*L/12
            p.rect((xx,y,3.246),(.053,.06,6.47),post15)
        for z in (.19,3.201,6.327):
            p.rect((R,y,z),(L,.071,.063),post15)
        screenwire(n,(.146,y,.058),(L-.146,y,.058),6.191,.071 if k==0 and first else .139,.0067 if k==0 and first else .0051)
    # Edge adjacent to the glass pavilion carries a solid acoustic lining
    for start,end in [(0,7.52),(11.89,L)]:
        for j in range(8):
            length=(end-start)/8
            p.rect((start+(j+.5)*length,yy+sg*.144,2.977),(length-.018,.104,5.84),grey15)
        p.rect(((start+end)/2,yy+sg*.078,2.31),(end-start,.041,.123),beam15)
        for i in range(12):
            p.rect((start+.145+i*.238,yy+sg*.059,2.327),(.125,.022,.142),grey15,M.Rotation(.5,3,'Y'))
    for x in (0,L):
        p.rect((x,C,6.388),(.275,D+.124,.452),beam15)
        for y in (0,D):p.rect((x,y,3.336),(.357,.366,6.653),beam15)
        p.rect((x,C,6.02),(.192,.153,.534),beam15)
    for y in (0,D):
        for x in (7.403,17.77,21.201):
            p.rect((x,y,6.637),(.324,.409,.118),coal15)
            p.rect((x,y+.194*(1 if y==0 else -1),6.641),(.316,.04,.103),courtlights)
        for i in range(2):
            x=R*i
            tube(p,(x+.197,y,6.062),(x+6.59,y,.198),.057,post15,10)
            tube(p,(x+7.017,y,.198),(x+13.167,y,6.062),.062,post15,10)
    for xx in ((L/3,) if k==0 and first else (L/3,2*L/3)):
        tube(p,(xx,.071,6.27),(xx,D-.071,6.27),.069,beam15,10)
    # Woven panel screens are geometry. Floor markings and hoop are independent
    if k==0 and first:
        cub(p,.04,L-.04,D+.09,D+.24,0,2.245,low15)
        cub(p,0,L,D+.053,D+.281,2.23,2.283,beam15)
        for j in range(11):
            x=1+j*2.4
            p.rect((x,D+.086,1.119),(.022,.016,2.238),anchor15)
        for z in (.26,2.08):p.rect((R,D+.077,z),(L,.037,.036),post15)
        # Low baffle and grill below the raised glass facade behind the hoop.
        cub(p,L+.23,L+.413,.064,D-.052,.044,2.57,slat15)
        for j in range(32):
            p.rect((L+.179,C,.26+j*.059),(.099,D-.108,.026),post15,M.Rotation(.297,3,'Y'))
        p.rect((L+.198,C,2.417),(.134,D-.123,.421),anchor15)
        p.rect((L+.197,C,.125),(.144,D-.19,.239),low15)
        for j in range(7):
            p.rect((L+.159,j*D/6,1.181),(.07,.047,1.966),beam15)
    else:
        for xx in (5.71,15.01,19.35):courtbench(g,xx,yout+.43*sg,.017,-sg,chairblue if k%2 else paleglass)
    for j in range(8):b.rect((R,.111+.038*j,.013),(L,.022,.009),slat15)
    for v,nam in [(p,'立柱、斜撑与节点'),(g,'篮架与球员席'),(n,'菱形球场围网'),(b,'场地面层与弧线')]:place(v,nam,SPA,c)
    for xx in [6.36,18.72]:light(c,(xx,C,6.39),971,6.73,'e1edff',39)
blind15=swatches('球场 · 浅青帘布','83b6bc 95c0c7 6fa0ab 6e9da9',rough=.62)
def glassbox15(P,x1,x2,w,d,j,mt):
    # Two pavilion sections, open terrace between, clerestories over the box
    a=Mesh();t=Mesh();pl=Mesh()
    cw=x2-x1;xc=(x1+x2)/2;cy=(w+d)/2
    cub(a,x1+.23,x2-.24,w+.17,d-.17,-.15,5.46,slit)
    for h,z in [(.149,.102),(.729,5.76),(.142,6.17)]:
        a.rect((xc,cy,z),(cw,d-w,h),beam15 if z>.2 else side)
    for k in range(2):
        y=w+.089 if k==0 else d-.089
        n=max(3,round(cw/1.267))
        for i in range(n):
            x=x1+cw*(i+.5)/n
            a.rect((x,y,2.802),(cw/n-.038,.055,5.317),r15.choice(sheen))
            a.rect((x-.5*cw/n,y,2.781),(.043,.137,5.37),post15)
        for z in [1.19,4.58,5.343]:
            a.rect((xc,y,z),(cw,.148,.067),post15)
    for x,s in [(x1+.103,-1),(x2-.101,1)]:
        n=10
        for i in range(n):
            y=w+(d-w)*(i+.5)/n
            a.rect((x,y,2.777),(.057,(d-w)/n-.04,5.237),r15.choice(sheen))
            a.rect((x,y-(d-w)*.5/n,2.783),(.118,.064,5.214),post15)
        for z in [1.074,4.56]:a.rect((x,cy,z),(.15,d-w,.069),beam15)
        a.rect((x+s*.064,w+.922,2.79),(.136,1.82,5.255),grey15)
        if x1<.2 and s==-1:
            a.rect((x+s*.074,d-1.921,2.79),(.142,3.814,5.255),grey15)
            a.rect((x+s*.171,cy+2.371,1.751),(.029,2.524,.085),beam15)
            if j==1:
                for lineY in [w+1.994,w+8.443]:
                    for n in range(12):
                        a.rect((x-.089+.014*cos(n*3.142),lineY+n*.059,1.536),(.044,.067,2.837),blind15[(n*5)//3%4])
                a.rect((x-.142,cy,1.011),(.076,d-w-.21,.046),rim15)
                for n in range(10):
                    a.rect((x-.169,w+.4+n*1.313,.593),(.043,.043,1.112),rail15)
            arrowx=x+s*.19
            for direction in [-1,1]:tube(a,(arrowx,cy+3.612,1.751),(arrowx,cy+3.131,1.751+direction*.424),.063,beam15)
    # Folded aluminum kerb and light slit over the meadow
    cub(a,x1+.23,x2-.23,w+.21,d-.205,6.121,6.253,mt)
    for xx in [x1+.088,x2-.088]:
        a.rect((xx,cy,6.287),(.177,d-w,.318),beam15)
        a.rect((xx,cy,6.471),(.206,d-w+.145,.075),post15)
    for y in [w+.111,d-.109]:
        a.rect((xc,y,6.298),(cw,.211,.32),beam15)
        a.rect((xc,y,6.463),(cw+.036,.249,.078),post15)
    v=w+1.767 if j in [0,2] else d-1.772
    length=cw-1.828
    t.rect((xc,v,6.436),(length,1.287,.297),anchor15)
    for i in range(9):
        t.rect((xc+(i-4)*length/9,v,6.603),(length/9-.072,1.135,.079),r15.choice([frost,paleglass,low15]))
    if x1<.2:
        for i in range(4):
            y=w+3.422+1.058*i
            t.rect((x1+1.11,y,6.737),(.704,.941,.924),beam15)
            t.cyl((x1+1.11,y,7.205),(x1+1.11,y,7.232),.288,slat15,14)
            for z in range(5):t.rect((x1+.747,y,6.52+z*.109),(.038,.846,.061),slat15)
    for jx in range(int((d-w-1.61)*cw*4.6)):
        x=r15.uniform(x1+.28,x2-.28);y=r15.uniform(w+.36,d-.36)
        q=r15.uniform(.048,.17)
        if abs(y-v)>.72:
            pl.patch([(x-q,y,6.253),(x+.078,y-.051,6.253),(x+q,y+.05,6.252),(x,y+.1,6.253+r15.uniform(.001,.051))],r15.choice(roofplant))
    for m,nam in [(a,'玻璃体和白色压顶'),(t,'天窗、风机与铝边'),(pl,'屋顶草层')]:
        newpiece15(m,nam,SPU,P)

roofTrees15=[]
def tier15(k):
    start=(k-1)*pitch;x0=start+1.67;x1=start+28.33;h=H1+k*rise
    deck=Mesh();f=Mesh();g=Mesh()
    # Grey base and louvered end caps
    xf=max(-14.3,start)
    cub(deck,xf,start+30.002,3.78,64.73,-.02,h-.258,slat15)
    cub(deck,start,start+30.,3.49,64.875,h-.461,h-.001,terra15)
    cub(deck,start,start+30.,3.51,64.879,h-.664,h-.326,anchor15)
    if not k:
        for y in [6.42,17.9,31,46,60.15]:
            cub(deck,start+.66,start+1.33,y-.326,y+.326,-.02,h-.154,side)
            cub(deck,start+9.75,start+10.29,y-.317,y+.317,-.02,h-.103,side)
    if k==0:
        # Set-back charcoal glazing and a white soffit close the ground-level shadow.
        cub(deck,-29.97,-14.12,3.552,64.717,h-.67,h-.529,side)
        cub(deck,-27.032,-14.284,6.35,64.725,-.02,h-.598,slit)
        for j in range(44):
            y=6.532+j*1.321
            deck.rect((-27.079,y,2.225),(.126,1.269,4.238),screen15 if j%4 else cold[2])
            deck.rect((-27.168,y-.63,2.424),(.084,.059,4.742),post15)
        for hh in (.17,2.562,4.411):
            deck.rect((-27.129,35.451,hh),(.161,58.47,.088),post15)
        for j in range(13):
            y=6.412+4.31*j
            f.rect((-28.722,y,h-.726),(.134,3.43,.027),courtlights)
            if not j%2:light(s15,(-28.722,y,h-.798),175,2.653,'e5eaff',84)
        for j in range(6):
            deck.rect((-25.971+j*2.255,6.251,2.417),(2.199,.155,4.593),screen15)
        for j in range(15):
            deck.rect((-22.027,3.489,4.699+j*.039),(15.293,.139,.021),post15)
    for y in (3.44,64.872):
        for i in range(20):
            height=h-rise+i*.135
            f.rect((start+15.,y,height),(30,.149,.086),slat15)
    for row in range(2):
        Y=4.08+row*31.29
        P=s15@pose(x0,Y)
        P.translation.z=h
        straight=(k in [1,3])
        c=P@pose(0,0 if straight else 13.25)
        court15(c,k,row==0)
        L=0 if not straight else 14.51;J=13.144 if not straight else 27.64
        glassbox15(P,0,7.59,L,J,k,r15.choice(roofgreens))
        glassbox15(P,11.62,26.66,L,J,k,r15.choice(roofgreens))
        # Mid-level terrace beams behind the court. Discrete louvres, wall return and upper balustrade.
        gy=Y+13.25 if not straight else Y
        boxy=Y+L
        for xx in (x0,x1):
            for y in [Y,Y+13.81,Y+27.64]:
                f.rect((xx,y,h+3.291),(.328,.334,6.582),beam15)
            f.rect((xx,Y+13.819,h+6.46),(.285,27.947,.373),beam15)
            tube(f,(xx,boxy+.28,h+.244),(xx,boxy+6.571,h+5.942),.079,beam15)
        for y in (Y,Y+27.64):
            f.rect((x0+13.33,y,h+6.431),(26.995,.317,.434),beam15)
            for dx in [7.126,13.332,20.169]:
                f.rect((x0+dx,y,h+3.312),(.208,.209,6.592),beam15)
        for y in (Y-.299 if not straight else Y+27.94,):
            for xx,W in [(x0+3.772,7.42),(x0+19.187,14.85)]:
                g.rect((xx,y,h+2.685),(W,.181,5.191),slat15)
                for hz in range(39):
                    g.rect((xx,y+(.14 if straight else -.14),h+.159+.135*hz),(W,.188,.058),post15,M.Rotation(.211,3,'X'))
                for dx in range(5):
                    g.rect((xx+W*(dx-2)/4,y+(.18 if straight else -.18),h+2.68),(.065,.211,5.19),beam15)
        for xx in (x0-.126,x1+.126):
            for i in range(5):f.rect((xx,Y+14.08+i*.132,h-.179),(.137,.06,.219),low15)
        # Courtyard edging and clear glazing between the two boxes
        for y in [Y+L+.322,Y+J-.32]:
            divider(g,(x0+7.62,y,h),(x0+11.547,y,h),1.15,.147,1.26,post15,0)
        if k:
            for j in range(8):
                w=Y+1.47+3.504*j
                for z in range(19):
                    f.rect((start-.013,w,h-rise+.076+z*.138),(.142,3.441,.087),slat15)
        for y in [Y+3.,Y+14.3,Y+25.64]:
            f.rect((x1+.446,y,h+6.711),(.065,.066,1.098),slat15)
            f.rect((x1+.446,y,h+7.242),(.55,.109,.16),coal15)
            f.rect((x1+.446,y-.072,h+7.242),(.498,.031,.129),courtlights)
        # Only B2 is legible in the matched photograph.
        if (('B' if row==0 else 'A')+str(k+1)) in words15['courts']:
            anchor=P@pose(-.124,26.44 if straight else 1.047,-pi/2)
            for n,st in enumerate(('B' if row==0 else 'A')+str(k+1)):
                sign(st,((n-.5)*.619+.33,-.089,1.703),1.187,anchor,white15,SPT)
        for idx in (0,1):
            x=x0+7.46+idx*11.01;y=33.357+(row-.5)*.3
            g.rect((x,y,h+.085),(2.61,1.09,.166),anchor15)
            g.rect((x,y,h+.178),(2.43,.947,.041),r15.choice(roofgreens))
            if row==0:roofTrees15.append((x,y,h+.207,4.159 if k else 5.32,1.642))
    # silver posts on three sides
    divider(g,(start+.011,64.55,h),(start+30,64.55,h),1.248,.157,1.43)
    if k==0 or k==3:
        xx=start if not k else start+29.88
        divider(g,(xx,3.65,h),(xx,64.51,h),1.21,.165,1.42)
    for xx in [start+.05,start+26.634]:
        if xx>=-13:
            divider(g,(xx,1.37,wallH(xx)),(xx,3.481,h),1.115,.126,1.42,post15,0)
    if k:
        for dx in [8.53,13.532,23.71]:
            xx=start+dx;hh=wallH(xx)
            f.rect((xx,1.53,hh+.141),(1.798,1.23,.358),post15,M.Rotation(-.0892,3,'Y'))
            f.rect((xx,1.52,hh+.334),(1.664,1.09,.104),r15.choice(roofgreens),M.Rotation(-.0892,3,'Y'))
            roofTrees15.append((xx,1.54,hh+.35,4.188+.38*cos(xx*.38),1.26+.21*sin(xx*.573)))
    for a,b in [(deck,'阶地与阴影缝'),(f,'钢框白梁与百叶'),(g,'观景扶手与花槽')]:
        newpiece15(a,'屋顶 '+str(k+1)+' · '+b,SPU,s15)
for k in range(4):tier15(k)
# Far end. Sloping masonry return and a planted end terrace.
m=Mesh()
cub(m,90.,97.175,.92,64.58,-.05,13.931,slat15)
cub(m,90.,97.103,.02,64.777,13.916,14.03,terra15)
for y in [3.66,12.63,21.6,30.57,39.54,48.51,57.48]:
    m.rect((97.208,y+2,6.9),(.182,8.904,13.788),r15.choice(gabions))
    for a in range(5):m.rect((97.312,y+2,.184+a*2.69),(.184,8.993,.151),post15)
divider(m,(97.056,.426,14.03),(97.056,64.726,14.03),1.18,.148,1.42)
place(m,'端景回折 · 石笼与扶手',SPW,s15)









def saplings15():
    g=Mesh()
    bark=solid('支撑木 · 风化栗色','8e7351',.72,stain=(6.3,'624d38'))
    ribbon=solid('树箍 · 墨绿','395247',.63)
    for j,(x,y,z,h,w) in enumerate(roofTrees15):
        if y>4:continue
        for k in range(3):
            a=k*tau/3+j*.327
            a0=(x+.533*cos(a),y+.518*sin(a),z-.038)
            a1=(x+.134*cos(a),y+.136*sin(a),z+1.474)
            tube(g,a0,a1,.033,bark,8)
            tube(g,a1,(x-.016,y+.04,z+1.38),.024,ribbon,8)
        tube(g,(x-.021,y+.059,z+1.347),(x-.021,y+.059,z+1.411),.123,ribbon,9)
    place(g,'斜撑与护树圈',SPT,s15)
saplings15()
