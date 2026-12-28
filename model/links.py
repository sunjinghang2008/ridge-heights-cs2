# Local x now runs from the Boxue threshold to the return beside the metal logotype.
Q0=Q
L0=L
oldx=SX;oldy=SY
SX=SY=1.
Q=J
L=BX
fork=J-6.22;foot=J-1.58

def balustrade(m,x,u,y,z,v,sign,accent):
    def pt(t,h,offset=0):return (x+t*(u-x),y+sign*offset,z+h+t*(v-z))
    def beam(dz,w,th,mat,d=0):
        m.span(pt(0,dz,d),pt(1,dz,d),w,th,mat)
    beam(-.214,.183,.382,por)
    beam(.016,.183,.094,accent)
    beam(.093,.152,.066,bright)
    beam(-.411,.19,.033,drip)
    beam(-.314,.039,.032,pilot,.092)
    beam(.202,.056,.051,ivory)
    beam(1.174,.063,.062,ivory)
    beam(1.249,.091,.047,rail)
    n=math.ceil((u-x)/1.42)
    for i in range(n*9+1):
        t=i/(n*9)
        r=.024 if i%9 else .057
        p=pt(t,.66)
        m.rect(p,(r,r,1.119 if i%9 else 1.166),ivory)
        if not i%9:
            m.rect(pt(t,.176),(.089,.093,.134),drip)
            m.rect(pt(t,1.216),(.062,.086,.026),brass)
    m.cyl(pt(0,.925,-.077),pt(1,.925,-.077),.031,rail,10)
    for i in range(n+1):
        m.cyl(pt(i/n,.921),pt(i/n,.921,-.077),.017,rails,7)
def deck(m,x,u,a,b,z):
    y=(a+b)/2; cen=(x+u)/2; l=u-x
    m.rect((cen,y,z-.215),(l,b-a,.352),soff)
    m.rect((cen,y,z-.023),(l,b-a,.046),flooring)
    for i in range(1,round(l/.745)):
        m.rect((x+l*i/round(l/.745),y,z+.001),(.009,b-a,.002),tilejoint)
    n=round((b-a)/.51)
    for i in range(1,n):
        m.rect((cen,a+(b-a)*i/n,z+.001),(l,.006,.002),tilejoint)
    for yp in (a+.37,b-.37):
        m.rect((cen,yp,z-.531),(l,.236,.325),side)
        m.rect((cen,yp,z-.691),(l,.263,.046),side)
        m.rect((cen,yp,z+.001),(l,.052,.004),jade)
    for i in range(round(l/3.6)):
        xp=x+l*(i+.5)/round(l/3.6)
        m.rect((xp,y,z-.442),(.166,b-a-.43,.128),side)
        m.rect((xp,y,z-.519),(.104,1.15,.043),down)
def stair(m,a,b,z,v,mt):
    n=12;dx=(foot-fork)/n;dz=(v-z)/n
    y=(a+b)/2
    m.span((fork,y,z-.225),(foot,y,v-.225),b-a,.253,bright)
    for j in range(n):
        top=z+dz*(j+1 if dz>0 else j)
        x=fork+(j+.5)*dx
        m.rect((x,y,top-.157),(dx+.001,b-a-.061,.255),por)
        m.rect((x,y,top-.0165),(dx+.017,b-a-.081,.033),tread)
        for k in (0,1):
            m.rect((x-(dx/2-.034-k*.032)*(1 if dz>0 else -1),y,top+.002),(.017,b-a-.13,.004),rails)
    for yp,sig in [(a+.055,-1),(b-.055,1)]:
        balustrade(m,fork,foot,yp,z,v,sig,mt)
        m.span((fork,yp-sig*.24,z-.343),(foot,yp-sig*.24,v-.343),.182,.24,side)
    deck(m,foot,Q,a,b,v)
    for yp,sig in [(a+.055,-1),(b-.055,1)]:
        balustrade(m,foot,Q,yp,v,v,sig,mt)
    m.rect((foot+.24,y,v+.002),(.145,b-a-.21,.005),mt)
    lamp('梯脚灯',W(foot+.45,y,v+1.6),39,'ffdfaf','AREA',1.25,W(foot-.88,y,v))

def screenwork(m,a,b,y,z,ht,sg):
    # The vertical screens are open at the top and have no roof panels.
    n=math.ceil((b-a)/.76)
    for i in range(n+1):
        x=a+(b-a)*i/n
        m.rect((x,y,z+.5*ht-.162),(.112,.156,ht+.452),ivory)
        m.rect((x,y,z-.277),(.203,.243,.125),drip)
        m.rect((x,y,z+ht-.143),(.151,.178,.129),frame)
    for h in [1.195,ht-1.14,ht-.26,ht-.101]:
        m.rect(((a+b)*.5,y-sg*.059,z+h),(b-a,.085,.092),ivory)
    for i in range(n*4+1):
        x=a+(b-a)*i/(n*4)
        m.rect((x,y-.067*sg,z+ht-.707),(.024,.029,1.021),rail)
def banner12(m,a,b,y,z,chars,group,h=.766):
    # Letter outlines face the court and are part of the same bridge assembly.
    m.rect(((a+b)/2,y,z),(b-a,.032,h),cloth)
    for v in [z-h*.5+.013,z+h*.5-.013]:m.rect(((a+b)/2,y+.018,v),(b-a,.021,.019),terracotta)
    # Blank positions preserve the outer crop of the reference photograph.
    n=len(chars)
    text_relief(chars,[(b-(b-a)*(j+.5)/n-ox,y+.023-oy,z) for j in range(n)],min(h*.898,(b-a)*.914/n),M([[-1,0,0],[0,0,1],[0,1,0]]),printgold,group,.008,.001,'廊侧横幅','simsun.ttc')
def build_links():
    for k in bridged:
        group=collection(f'{k:02}F  '+('平段与双向分梯' if k==5 else '露天平桥'),LINK)
        half=2.08 if k==5 else 2.08-.056*oldy
        a,b=middle-half,middle+half
        z=H[k-1]+.33
        end=fork if k==5 else J
        m=Mesh()
        deck(m,BX,end,a,b,z)
        for y,sg in ((a+.055,-1),(b-.055,1)):
            balustrade(m,BX,end,y,z,z,sg,jade if k!=5 else clay)
            if k in (3,13):
                screenwork(m,BX+.115,end-.133,y,z,3.25 if k==13 else 2.78,sg)
        for x in (BX+.24,end-.24):
            m.rect((x,middle,z+.002),(.042,b-a-.11,.005),drip)
        for x in (BX+.46,end-.4):
            m.rect((x,middle,z-.594),(.69,b-a-.12,.37),por)
        for x in (BX+3.9,end-3.9):
            lamp('桥面反射 '+str(k),(x,middle,z+.86),47,'ffe0b1','AREA',(4.58,1.31),(x,middle,z))
        if k==13:
            banner12(m,end-14.03,end-.55,b+.098,z+.389,words15['bridge']['13-下'],group)
            banner12(m,end-14.03,end-.55,b+.098,z+2.78,words15['bridge']['13-上'],group,.64)
        if k==8:banner12(m,end-10.36,end-.56,b+.112,z+.683,words15['bridge']['08'],group)
        if k==5:banner12(m,end-9.82,end-.36,b+.105,z+.672,words15['bridge']['05'],group)
        if k==3:banner12(m,end-10.42,end-.53,b+.113,z+1.618,words15['bridge']['03'],group)
        m.make(f'{k:02}F  主跨 · 桥面 · 扶手 · 檐灯',group)
        if k==5:
            # On the name side the upper flight is exposed to the camera.
            for j,(start,stop,mt) in enumerate(((a,middle,clay),(middle,b,jade))):
                m=Mesh();v=QH[3+j]+.33
                stair(m,start,stop,z,v,mt)
                m.rect((fork-.21,(start+stop)/2,z+.002),(.17,stop-start-.16,.005),mt)
                m.make('下行至栖梧阁四层' if not j else '上行至栖梧阁五层',group)
        else:assert QH[k-1]==H[k-1]
build_links()
Q=Q0;L=L0;SX=oldx;SY=oldy
