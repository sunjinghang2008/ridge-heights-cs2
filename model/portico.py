# Freestanding columns and a thin glazed lobby shell. Nothing behind the shell is a floor plan.
q=Mesh();e=Mesh();t=Mesh();z=H[1]
q.rect((L*.5,D*.5,z-.43),(L-.12,D-.04,.158),under)
q.rect((L*.5,D*.5,.056),(L+1.24,D+.8,.145),granite)
for j in range(28):
    for k in range(9):
        q.rect((.92+j*1.88,.9+k*1.79,.146),(1.86,1.77,.047),paving)
for yy in (.68,6.45,14.25):
    for x in (1.25,8.68,16.1,24.26,32.46,40.76,49.0):
        if yy>5 and x>10:continue
        radius=.43 if x==1.25 else .51
        t.cyl((x,yy,.158),(x,yy,z-.42),radius,bright,40)
        t.cyl((x,yy,.15),(x,yy,.37),radius+.067,granite,40)
        t.cyl((x,yy,.365),(x,yy,.421),radius+.086,drip,40)
        t.cyl((x,yy,z-.755),(x,yy,z-.456),radius+.071,por,40)
        t.cyl((x,yy,z-.796),(x,yy,z-.754),radius+.075,drip,40)
for x in (1.25,8.68,16.1,24.26,32.46,40.76,49.0):
    q.rect((x,D*.5,z-.712),(.44,D-.33,.419),bright)
for y in (.79,6.44,14.22):
    q.rect((L*.5,y,z-.676),(L-.27,.49,.39),bright)
for j in range(1,22):
    q.rect((j*2.36,D*.5,z-.519),(.018,D-.61,.02),drip)
for j in range(1,7):
    q.rect((L*.5,j*2.32,z-.522),(L-.76,.024,.02),drip)
# Bright inside surface on the near end of the building.
q.rect((32.37,9.2,2.96),(40.42,13.06,5.58),deep)
q.rect((10.445,7.45,2.91),(3.38,10.85,5.55),warm)
wall(q,'W',1.95,5.95,.178,z-.51,8.66,.21,bright,5)
for k in range(1,6):
    q.rect((8.642,3.98,.17+k*.882),(.03,3.96,.011),side)
for j in range(2):
    y=6.44+j*3.08
    sashbay(e,'W',y,y+2.54,.28,4.68,8.61,3,'clear',[1] if j==0 else [],'normal')
    e.rect((8.49,y+1.22,3.07),(.055,2.52,.095),drip)
    e.rect((8.47,y+1.23,1.27),(.082,2.52,.053),rail)
    for y1 in (y+1.21,y+1.32):e.cyl((8.404,y1,1.18),(8.404,y1,2.17),.024,rail,10)
q.rect((8.251,8.95,4.608),(1.25,6.7,.195),warm)
e.rect((7.63,8.95,4.57),(.028,6.55,.039),down)
for j in range(6):
    x=11.6+j*6.64
    sashbay(e,'S',x,x+5.64,.38,4.76,2.515,6,'blue',[0,1,3] if j<3 else [2,5])
    q.rect((x+6.13,2.63,2.83),(1,.55,5.19),warm)
    e.rect((x+2.82,2.409,1.32),(5.66,.042,.107),frost)
q.rect((33.01,2.366,4.9),(39.9,.88,.245),bright)
q.rect((33.01,2.05,4.92),(39.96,.442,.08),drip)
q.rect((5.19,15.481,.826),(4.72,.76,1.28),terracotta)
q.rect((5.19,15.481,1.47),(4.87,.88,.11),warm)
for j in range(5):
    for x in (3.39,6.52,11.08,15.63,21.19,29.49,39.62,46.48):
        y=1.98+j*3.004
        e.rect((x,y,z-.565),(1.234,.13,.082),down if j%2 else strip)
for x in (3.88,7.2,13.55,25.48,37.9):
    for y in ((3.76,9.85,13.86) if x<9 else (1.29,)):
        lamp('廊下灯池',W(x,y,5.02),282 if x<10 else 142,'ffead6','AREA',(3.35,2.28),W(x-1,y,.23))
lamp('柱廊反射',W(3.65,4.6,1.04),395,'fff4e4','AREA',(4.7,6.1),W(2.5,5,6.3))
lamp('门厅洗墙',W(5.62,4.26,2.7),403,'ffdfb0','AREA',(3.1,3.18),W(8.77,4.81,2.72))
lamp('门廊灯光',W(2.63,10.49,2.9),192,'ffb56f','AREA',(4,2),W(.25,10.1,2.74))
lamp('地坪余光',W(.56,11.79,3.97),346,'ffc198','AREA',(4.5,3),W(-6,12.1,.15))
q.make('柱廊 · 拼缝与天花',BASE,bev=.018)
t.make('首层 · 圆柱与底座',BASE,bev=.012)
e.make('入口 · 玻璃铝框',BASE)
def lantern(mesh,x,y,zt,h):
    mesh.cyl((x,y,zt+.36),(x,y,h),.018,redsteel,6)
    mesh.ell((x,y,zt),(.512,.512,.446),redsilk,24,15)
    for a in range(16):
        theta=tau*a/16
        points=[]
        for k in range(10):
            phi=pi*(.133+.734*k/9)
            points.append((x+.513*sin(phi)*cos(theta),y+.513*sin(phi)*sin(theta),zt+.449*cos(phi)))
        for b,c in zip(points,points[1:]):mesh.cyl(b,c,.0116,redrib,5)
    for off in (-.46,.398):mesh.cyl((x,y,zt+off),(x,y,zt+off+.067),.239,gold,24)
    mesh.cyl((x,y,zt-.52),(x,y,zt-.59),.062,gold,12)
    mesh.cyl((x,y,zt-.59),(x,y,zt-.961),.036,redrib,12,.093)
    mesh.cyl((x,y,zt-.598),(x,y,zt-.656),.06,gold,8)
    lamp('纱灯',W(x,y,zt+.57),13,'ff521b','POINT',.33)
m=Mesh()
for x in [1.8,6.64]:
    for j in range(6):
        lantern(m,x,7.22+1.261*j,4.36+sin(.55*j)*.035,z-.61)
m.make('灯笼 · 铜箍与流苏',BASE)
