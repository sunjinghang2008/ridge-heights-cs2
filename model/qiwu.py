# Qiwu · a 13-storey gallery facade with a ventilated ceramic end panel
QWALL=collection('01  瓷板 · 梁柱 · 叠涩',QI)
QGLASS=collection('02  玻璃 · 窗扇 · 设备格栅',QI)
QTRIM=collection('03  阳台 · 晾衣杆 · 花器',QI)
QTOP=collection('04  栖梧阁 · 楼名与冠部',QI)
linen=swatches('54  垂帘','c7c8be 819ead 719193 8c928f b2a08a 738c9c',rough=.8)
leaf=swatches('55  吊兰','456536 537844 798647 719332 607a38',rough=.67)
terra=swatches('56  陶板','a44832 9e4232 ac4935 9f4533 974435',rough=.73)
glacier=solid('57  栏板青釉','588288',.26,.38,coat=.22)
def box(mesh,x,u,a,b,z,v,mt):
    mesh.rect(((x+u)/2,(a+b)/2,(z+v)/2),(u-x,b-a,v-z),mt)
def flower(m,x,y,z):
    m.rect((x,y,z+.114),(.74,.25,.23),rnd.choice([warm,terracotta,por]))
    m.rect((x,y,z+.23),(.78,.28,.062),por)
    for j in range(37):
        p=V((x+rnd.uniform(-.33,.33),y+rnd.uniform(-.09,.09),z+.25))
        a=rnd.random()*tau;d=V((cos(a),sin(a),0));off=V((-sin(a),cos(a),0))*.049
        tip=p+d*rnd.uniform(.07,.27)+V((0,0,rnd.uniform(.07,.43)))
        mid=(p+tip)/2+V((0,0,.09))
        m.patch((p,mid+off,tip,mid-off),rnd.choice(leaf))
def balcony(s,w,m,k,j,a,b,z,t):
    F=extr('qS',s);G=extr('qS',m)
    lit=(k*19+j*7)%13 in [0,1,3,4,7]
    F(a,b,z+.06,t-.28,2.015,.31,deep)
    F(a,a+.18,z+.11,t-.14,.0,2.13,bright)
    F(b-.15,b,z+.11,t-.18,.012,2.2,por)
    F(a+.09,b-.06,t-.39,t-.285,.09,1.98,under)
    F(a+.08,b-.07,z+.08,z+.18,.06,1.99,paving)
    if k==3:
        # High transom and a row of horizontal sun-breakers on the tall gallery.
        for u in range(4):
            G(a+.18,b-.15,t-1.434+u*.18,t-1.374+u*.18,.315,.265,drip)
        for u in [a+.23,(a+b)/2,b-.227]:G(u-.023,u+.023,t-1.44,t-.32,.411,.076,teal)
        G(a+.18,b-.15,t-1.545,t-1.444,.26,.439,por)
    # Pair of recessed glazed door leaves, curtains and a ventilated service bay
    wall(s,'qS',a+.19,a+.43,z+.16,t-.38,1.72,.35,por)
    sashbay(w,'qS',a+.45,b-1.12,z+.195,t-.61,1.81,4,'clear',[1,2,3] if lit else [],'normal',k+j)
    G(a+.38,b-1.05,t-.59,t-.38,1.74,.31,por)
    if rnd.random()<.77:
        u=rnd.uniform(.14,.5)
        for i in range(6):
            G(a+.49+i*u/6,a+.492+(i+1)*u/6,z+.246,t-.66,1.777-.021*(i%2),.044,linen[(j+2*k)%len(linen)])
    G(b-1.11,b-1.025,z+.172,t-.4,1.24,.63,side)
    G(b-1.025,b-.154,z+.158,z+.34,.4,1.57,side)
    grate(m,'qS',b-.99,b-.182,z+.339,z+1.31,.55,.093)
    G(b-.979,b-.177,z+1.31,z+1.374,.47,1.39,drip)
    G(b-.975,b-.198,z+1.38,t-.53,1.91,.10,glass[(j+k)%6])
    for v in [b-.94,b-.225]:G(v-.028,v+.028,z+1.35,t-.52,1.89,.105,sash2)
    if k==3 or (j+k)%3==0:
        for r in range(5):
            h=z+1.53+.131*r
            G(b-.937,b-.204,h,h+.033,.634,.14,rails)
        for u in (b-.928,b-.22):G(u-.023,u+.023,z+1.32,z+2.102,.661,.056,rail)
    for v in (b-.76,b-.49):
        m.cyl(P('qS',v,1.69,z+.26),P('qS',v,1.69,t-.27),.064,side,8)
    for yy in (.662,1.019):
        m.cyl(P('qS',a+.123,yy,t-.744),P('qS',b-.99,yy,t-.744),.022,rail,8)
        for xx in (a+.401,b-1.219):m.cyl(P('qS',xx,yy,t-.744),P('qS',xx,yy,t-.348),.017,rail,7)
    if lit or (j+k)%4==0:G(a+.81,b-1.36,t-.451,t-.397,1.23,.092,down if lit else under)
    G(a+.142,b-.125,z+.165,z+.465,.075,.18,por)
    G(a+.121,b-.118,z+.461,z+.506,.049,.207,drip)
    G(a+.121,b-.118,z+1.31,z+1.376,.061,.128,teal)
    G(a+.121,b-.118,z+1.22,z+1.257,.093,.066,rail)
    for r in range(26):
        v=a+.21+(b-a-.421)*r/25
        G(v-.012,v+.012,z+.498,z+1.33,.116,.027,teal)
    for v in (a+.24,(a+b)/2,b-.24):
        G(v-.026,v+.026,z+.435,z+1.316,.093,.067,teal)
    if (k+j)%4!=2:
        G(b-.931,b-.173,z+.49,z+1.31,.085,.048,glacier if j!=5 else terracotta)
    if rnd.random()<.22:flower(m,a+.79,A+.391,z+.224)
    if (k*7+j*11)%6==2:
        # A towel is draped over the inner rail
        x=a+rnd.uniform(.46,1.65)
        G(x,x+.56,z+.733,z+1.393,.031,.043,rnd.choice(linen))
        G(x,x+.56,z+1.36,z+1.392,.045,.183,linen[0])
        G(x,x+.56,z+.768,z+.802,.017,.022,por)
def towerQ(k):
    z,t=QH[k-1:k+1];s=Mesh();m=Mesh();w=Mesh();tag=f'栖梧阁 {k:02}F  '
    bridge=k in (3,4,5,8,13)
    F=extr('qS',s);G=extr('qS',m)
    # Uninterrupted glazed return, with all four previous openings removed.
    box(s,Q+.28,END-5.46,A+2.46,B-.28,z-.26,z+.07,under)
    box(s,Q+.61,END-5.22,A+3.02,B-.52,z+.01,t,deep)
    if k>1:
        for f,l,r in [('qN',Q,END-4.71),('qW',A+1.23,B)]:
            F0=extr(f,s)
            F0(l,r,z-.3,z+.23,-.042,.47,bright)
            F0(l,r,z+.222,z+.302,-.081,.48,drip)
    for f,lo,hi in (('qW',A+1.23,B),('qN',Q,END-4.71)):
        n=6 if f=='qN' else 3
        for j in range(n):
            a=lo+(hi-lo)*j/n;b=lo+(hi-lo)*(j+1)/n
            wall(s,f,a,a+.491,z+.071,t-.19,.0,.51,por)
            wall(s,f,b-.397,b,z+.068,t-.25,.016,.49,por)
            wall(s,f,a+.46,b-.34,z+.054,z+.846,.06,.36,por)
            wall(s,f,a+.46,b-.35,t-.786,t-.221,.055,.34,por)
            sashbay(w,f,a+.467,b-.38,z+.84,t-.767,.272,6,'clear',([1,2,3] if (k*3+j*7)%5 in (0,1) else []),'normal',k)
            if k!=1 and f=='qW':
                shade(m,f,a+.452,b-.332,z+.717,.18,3)
    s.make(tag+'背立面与窗台',QWALL,bev=.017)
    w.make(tag+'蓝玻与百叶',QGLASS)
    m.make(tag+'遮阳格栅',QTRIM)
for k in range(1,len(QH)):towerQ(k)
runfile('round')
