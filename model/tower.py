# 01 · The two visible wall planes are built up piece by piece, without image projection.
L=52.80;D=16.21
H=[0,6.18,10.08,14.01,18.0,21.94,25.84,29.71,33.48,37.17,40.86,44.50,48.10,51.72,55.37,59.01,62.59,66.55,74.42]
QH+=H[7:13]+[52.24,56.04,59.84,63.64,67.44,71.24]
def P(side0,u,d,z):
    if side0=='qS':return (u,A+d,z)
    if side0=='qN':return (u,B-d,z)
    if side0=='qW':return (Q+d,u,z)
    if side0=='qE':return (END-d,u,z)
    if side0=='W':return (d,u,z)
    if side0=='S':return (u,d,z)
    if side0=='N':return (u,D-d,z)
    if side0=='E':return (L-d,u,z)
def face(batch,fac,u0,u1,z0,z1,d,depth,mat):
    if u1-u0<1e-4 or z1-z0<1e-4:return
    ctr=P(fac,(u0+u1)*.5,d+depth*.5,(z0+z1)*.5)
    batch.rect(ctr,(depth,u1-u0,z1-z0) if fac[-1] in ('W','E') else (u1-u0,depth,z1-z0),mat)
def extr(fac,mesh):
    return lambda *a:face(mesh,fac,*a)
def wall(mesh,f,a,b,z,t,d=0,depth=.28,mat=por,grid=0):
    F=extr(f,mesh); F(a,b,z,t,d,depth,mat)
    if grid>0:
        for j in range(1,grid):
            x=a+(b-a)*j/grid
            F(x-.007,x+.007,z,t,d-.004,.006,side)
def sashbay(c,f,a,b,z,t,d,n,mode='clear',lights=(),style='normal',left=0):
    # Real aluminum perimeter, intermediate mullions, recessed transoms, individually tinted panes.
    F=extr(f,c);w=(b-a)/n
    if mode=='void':base=dark
    elif mode=='blue':base=cold
    else:base=glass
    height=t-z
    sill=.065
    broad=height>1.55
    mid=z+.64*height
    rim=.061 if broad else .045
    for j in range(n):
        x0=a+j*w;x1=x0+w
        light=j in lights
        pane=(rnd.choice(sheen[:4]) if style=='white' else rnd.choice([sheen[0],sheen[1],sheen[1],sheen[4],sheen[5]])) if light else rnd.choice(base)
        F(x0+.016,x1-.016,z+.03,t-.02,d+.065,.044,pane)
        if light and f=='qS' and style=='normal' and (int(z)+left)%3!=0:pane=reslight[(left+j)%3]
        if not light and f in ('S','W') and broad and mode!='void' and (int(z*2.97)+j*7)%13 in (0,1):
            # Partial venetian shades seen through the blue exterior glass.
            nslats=3+(int(z*23)+j)%7
            for si in range(nslats):
                v=mid-.137-si*.083
                if v>z+.09:F(x0+.054,x1-.043,v,v+.023,d+.053,.01,cold[2])
        if light and broad:
            F(x0+.03,x1-.03,mid+.035,t-.045,d+.05,.013,rnd.choice([sheen[0],sheen[2],sheen[3],sheen[5]]))
            F(x0+.10,x1-.09,t-.24,t-.197,d+.046,.008,strip)
            if (j+int(z))%4==1:
                F(x0+.028,x0+w*.245,z+.075,t-.047,d+.041,.014,sheen[6])
                F(x0+.18,x0+.202,z+.071,t-.04,d+.014,.027,rails)
            if (j+int(2*z))%4 in (0,1):
                F(x0+.022,x1-.022,z+.072,z+.186+.052*(j%3),d+.037,.011,ink)
            if style in ('white','grid') and (j+int(z))%2==0:
                F(x0+.026,x1-.022,z+.34*height,z+.34*height+.029,d+.012,.019,sash)
        if broad and ((j+left)%3==1 or style=='grid'):
            F(x0+.041,x0+.069,z+.06,mid,d-.002,.05,sash2)
            F(x0+.06,x1-.04,mid-.091,mid-.06,d-.012,.05,sash2)
            if style!='grid' and (j+left)%6==1:F(x1-.157,x1-.09,z+.58,z+.63,d-.086,.08,ink)
        if mode!='void' and broad and not light and style!='grid' and rnd.random()<.16:
            # Upper hopper window, held ajar with a pair of lateral hinges.
            pa=V(P(f,x0+.042,d+.02,t-.061));pb=V(P(f,x1-.042,d+.02,t-.061));pc=V(P(f,x1-.042,d-.153,mid+.055));pd=V(P(f,x0+.042,d-.153,mid+.055))
            c.patch((pa,pb,pc,pd),rnd.choice(cold))
            for u,v in [(pa,pd),(pb,pc),(pc,pd)]:c.cyl(u,v,.023,sash,6)
    for i in range(n+1):
        u=a+w*i;s=rim*(.85 if 0<i<n else 1.15)
        F(u-s*.5,u+s*.5,z,t,d-.022,.14,sash if i%3 else sash2)
        if i%3==0:F(u-.012,u+.012,z,t,d-.031,.01,drip)
    for at in (z+.03,t-.035)+((mid,) if broad else ()):
        F(a,b,at-.032,at+.032,d-.028,.126,sash)
    if style=='grid' and broad:
        F(a,b,z+height*.34,z+height*.34+.045,d-.023,.106,sash2)
    F(a-.055,b+.055,z-.068,z-.018,d-.16,.27,drip)
    F(a,b,t-.026,t+.046,d-.05,.19,ink)
def grate(mesh,f,a,b,z,t,d,spacing=.14):
    F=extr(f,mesh)
    F(a,b,z,t,d+.072,.044,ink)
    n=max(1,int((t-z)/spacing))
    for i in range(n):
        y=z+i*(t-z)/n
        F(a,b,y,y+.036,d-.05,.141,rails)
    for u in (a,b):
        F(u-.033,u+.033,z,t,d-.065,.13,drip)
def guard(mesh,f,a,b,z,d,opaque=False,h=1.19,mt=rail):
    F=extr(f,mesh)
    if opaque:F(a,b,z+.05,z+.23,d-.083,.18,por)
    else:F(a,b,z,z+.16,d-.062,.17,side)
    n=math.ceil((b-a)/1.13)
    for i in range(n+1):
        u=a+(b-a)*i/n
        F(u-.026,u+.026,z+.12,z+h,d-.027,.054,mt)
        if i<n and opaque:
            F(u+.03,u+(b-a)/n-.03,z+.21,z+h-.14,d-.01,.019,screen)
        elif i<n:
            for j in range(1,7):
                p=u+(b-a)*(j/7)/n
                F(p-.010,p+.010,z+.17,z+h-.15,d-.011,.021,mt)
    for tip in (z+.18,z+h-.15,z+h-.035):
        mesh.cyl(P(f,a,d,tip),P(f,b,d,tip),.032 if tip>z+h-.1 else .02,mt,8)
def shade(mesh,f,a,b,z,d,k=4):
    F=extr(f,mesh)
    for j in range(k):
        F(a,b,z,z+.055,d-(j+1)*.12,.095,rail)
    for u in (a+.12,(a+b)/2,b-.12):
        F(u-.025,u+.025,z-.085,z,d-.12*k,.55,rails)
def terrace(st,w,fr,me,level,z,t):
    # The first section is open to the sky-side, with a top slab set back on piers.
    for y0,y1 in ((4.67,9.8),(10.3,15.88)):
        guard(me,'W',y0,y1,z+.065,.19,False,1.25,rail)
    me.rect((.47,10.05,(z+t)/2),(.42,.42,t-z),bright)
    me.rect((2.84,15.7,(z+t)*.5),(.45,.6,t-z),por)
    st.rect((3.5,9.93,t-.37),(6.97,12.35,.19),under)
    st.rect((3.5,9.95,z+.052),(6.98,12.18,.08),paving)
    for y in (3.82,7.86,11.94,15.96):
        me.rect((3.55,y,t-.495),(6.99,.175,.23),bright)
    for y in (5.6,9.43,13.89):
        me.rect((1.94,y,t-.487),(2.63,.12,.055),strip)
        me.rect((5.06,y,t-.487),(1.82,.12,.055),strip)
        lamp('挑檐漫反射 '+str(level),W(2.45,y,t-.66),115,'ecf9ff','AREA',(2.4,.44),W(2.36,y,z+.14))
        lamp('平台仰光 '+str(level),W(1.4,y,z+.58),116,'ddf4ff','AREA',(3.45,2.4),W(2.45,y,t-.48))
    wall(st,'W',3.67,16,z,t-.46,6.22,.32,por)
    sashbay(w,'W',4.5,10.3,z+.78,t-.86,6.105,7,'blue',(3,4,5),'white')
    sashbay(w,'W',11.56,15.23,z+.096,t-.86,6.105,4,'clear',(0,1,2,3),'white')
    wall(st,'S',.05,6.36,z,t-.41,4.51,.21,bright)
    wall(st,'N',2.96,6.4,z,t-.47,.12,.25,por)
    me.rect((.13,10.12,t-.465),(.25,12.34,.1),bright)
    me.rect((.17,10.16,t-.553),(.042,12,.035),strip)
    # Keep the slot readable at a distance even under a deep eave.
    me.rect((1.24,10.11,t-.49),(.15,11.98,.034),strip)
def level_shell(level):
    z,t=H[level-1:level+1]
    st=Mesh();w=Mesh();fr=Mesh();m=Mesh()
    deck=level in (7,13)
    tag=f'{level:02}F '
    # Continuous beams wrap past the corner, the outer wall is recessed between them.
    st.rect((L*.5,D*.5,z-.12),(L,D,.35),under)
    for f,span in [('W',D),('S',L),('E',D),('N',L)]:
        F=extr(f,st)
        F(-.02,span+.02,z-.42,z+.205,-.054,.36,bright)
        F(-.02,span+.02,z+.206,z+.258,-.028,.285,slit)
        F(-.065,span+.064,z+.243,z+.312,-.114,.372,drip)
        if f!='S':F(.016,span-.016,z-.477,z-.42,-.076,.3,drip)
        if level in (2,7,8,13,14,17):
            F(-.143,span+.12,z-.368,z-.15,-.21,.451,bright)
    # Left cheek and vertical pier on the corner of the high wing.
    st.rect((.31,.365,(z+t)/2),(.62,.73,t-z-.11),por)
    wall(st,'W',0,3.36,z+.288,t-.382,.006,.29,por,4)
    wall(st,'W',3.36,4.67,z+.29,z+.65,.006,.28)
    wall(st,'W',3.36,4.67,t-.78,t-.42,.006,.28)
    westlit=level<=7 or level in (8,9,10,11)
    sashbay(w,'W',3.36,4.66,z+.65,t-.78,.238,2,'clear',(0,1) if westlit else (),'grid')
    if deck:
        terrace(st,w,fr,m,level,z,t)
    else:
        wall(st,'W',4.65,6.67,z+.298,t-.412,.04,.28,por)
        wall(st,'W',6.67,D,z+.28,z+.565,.076,.38)
        wall(st,'W',6.67,D,t-.628,t-.42,.08,.33)
        wall(st,'W',D-.25,D,z+.29,t-.415,.028,.22)
        left_lights={2:[7],3:[3,4,5,6],4:[0,2,5,6],5:[2,7,8],6:[0,1,2,9,10],12:[]}.get(level,[])
        sashbay(w,'W',6.66,D-.18,z+.558,t-.63,.22,12,'clear',left_lights,'white',level%4)
        for a in (6.65,11.34,D-.21):
            face(w,'W',a-.07,a+.07,z+.365,t-.431,.082,.31,sash2)
    # Narrow return sea-blue strip and tall luminous stair lights.
    sw=extr('S',st)
    sw(.0,.66,z+.29,t-.39,.025,.3,por)
    sw(.63,7.88,z+.29,z+.61,.04,.26,por)
    sw(.63,7.88,t-.58,t-.4,.04,.26,por)
    lights={2:[0,1,3,4,5,6],3:[1,4,5,6],4:[5,6,7],5:[],6:[2,3,4],7:[0,1]}.get(level,[])
    sashbay(w,'S',.64,7.86,z+.61,t-.58,.237,8,'clear',lights,'normal',level%4)
    wall(st,'S',7.84,10.86,z+.305,t-.42,.039,.32,por,3)
    wall(st,'S',10.84,14.03,z+.268,z+.514,.042,.3)
    wall(st,'S',10.84,14.03,t-.582,t-.404,.035,.3)
    sashbay(w,'S',10.81,14.1,z+.51,t-.555,.33,4,'void',tuple(range(4)) if level<=13 and level!=4 else (),'white')
    for p in [10.9,12.43,14.0]:
        face(w,'S',p-.037,p+.037,z+.45,t-.52,.115,.25,sash2)
    if level>=14:
        for x,zz,dx,dz in [(12.73,z+1.41,.22,.34),(12.84,z+1.58,.19,-.13),(12.84,z+1.53,.0,-.28)]:
            m.cyl((x,.118,zz),(x+dx,.118,zz+dz),.020,diode,6)
    wall(st,'S',14.07,15.55,z+.29,t-.41,.025,.32)
    wall(st,'S',15.52,17.21,z+.289,z+.557,.04,.32)
    wall(st,'S',15.52,17.21,t-.751,t-.39,.04,.32)
    sashbay(w,'S',15.51,17.2,z+.558,t-.746,.367,2,'void',[0,1] if level in (2,3,5,7,8,9,10,11,12) else [],'grid')
    wall(st,'S',17.15,18.15,z+.301,t-.39,.035,.31)
    # Recessed eastern bays with cream framing, dark inset aluminium screens and service fins.
    for bay in range(4):
        a=18.1+bay*8.22;b=a+8.22
        SW=extr('S',st)
        SW(a,b,z+.045,z+.615,.738,.365,deep)
        SW(a,b,t-.755,t-.35,.72,.3,deep)
        SW(a,a+.32,z+.195,t-.22,.02,.97,side)
        SW(b-.41,b,z+.2,t-.19,.01,1.02,side)
        lit=(level in (12,13) and level!=12) or (level,bay) in [(9,0),(6,2),(6,1),(4,2),(8,3),(11,2),(12,2),(15,0),(15,3),(16,3)] or (level in (2,3,5) and bay%3==0)
        sashbay(w,'S',a+.32,b-1.76,z+.607,t-.746,.91,7,'void',([0,2,3,4,5] if lit else []),'white',bay+level)
        grate(w,'S',b-1.63,b-.47,z+.594,t-.736,.46,.207)
        m.rect((b-1.73,.51,(z+t)/2),(.15,.7,t-z-.27),drip)
        if level%5 in (1,3) or level==2:
            shade(m,'S',a+.42,b-1.91,z+.472,.68,4)
        if level in (7,13,14):
            guard(m,'S',a+.44,b-1.83,z+.18,.18,False,h=1.01,mt=rails)
        else:
            face(m,'S',a+.41,b-.42,z+.314,z+.39,.06,.28,ink)
    wall(st,'S',50.98,L,z+.3,t-.432,.045,.4,por)
    # Simplified return faces: continuous spandrels and restrained window modules.
    for f,sz,nn in [('N',L,6),('E',D,2)]:
        if f=='E' and level in bridged:
            a,b=opening(level)
            jamb(st,w,m,'E',level,z,t,a,b,.0,D)
            continue
        start=6.38 if deck and f=='N' else .0
        dx=(sz-start)/nn
        for j in range(nn):
            a=start+j*dx;b=a+dx
            wall(st,f,a,a+.86,z+.278,t-.365,.04,.32,por)
            wall(st,f,b-.45,b,z+.28,t-.37,.04,.36,por)
            wall(st,f,a+.86,b-.45,z+.29,z+.855,.046,.25)
            wall(st,f,a+.86,b-.45,t-.77,t-.413,.046,.3)
            sashbay(w,f,a+.86,b-.45,z+.844,t-.745,.286,6,'clear',[1,2] if (level+j)%5==0 else [])
    # Interior light blockers, not rooms or accessible interior circulation.
    st.rect((L*.5,1.62,(z+t)/2),(L-3,.1,t-z-.1),ink)
    st.rect((L*.5,10,(z+t)/2),(L-15,.16,t-z-.1),ink)
    st.make(tag+'梁与面板',FRAME,bev=.024)
    w.make(tag+'分格玻璃与五金',CURTAIN)
    m.make(tag+('开放平台与防护栏' if deck else '遮阳与防护栏'),RECESS if deck else TRIM)
for i in range(2,18):level_shell(i)
