# Kiosk with a planted forecourt and striped awning
P=pose(-16,44,pi/2)
m=Mesh()
m.rect((0,4,2.41),(16,8,4.86),por)
m.rect((0,4,4.91),(16.75,8.8,.26),frame)
m.rect((0,3.79,4.13),(16.4,8.84,1.19),jade)
m.rect((0,3.79,3.57),(16.45,8.91,.092),orange)
for i in range(13):
    x=(i-6)*1.18
    m.rect((x,-.046,1.91),(1.13,.16,3.33),rnd.choice(sheen))
    m.rect((x-.578,-.15,1.91),(.064,.13,3.38),ink)
for j in range(41):
    x=-8+j*.4;mt=bright if j%2 else jade
    m.rect((x,-1.43,3.32),(.4,2.07,.051),mt,M.Rotation(.176,3,'X'))
    m.rect((x,-2.45,3.03),(.398,.052,.27),mt)
for x in (-7.88,7.87,3,-3):
    m.cyl((x,-2.25,.03),(x,-2.25,3.24),.052,jade)
    light(P,(x,-1.26,3),123,1.7,d=105)
for x in (-6,6):
    m.rect((x,-.75,1.04),(1.33,.94,2.14),banner if x<0 else blue13)
    for z in range(5):
        m.rect((x,-1.23,.67+z*.25),(1.21,.074,.197),strip)
        for i in range(6):m.rect((x-.5+i*.2,-1.29,.67+z*.25),(.126,.104,.166),[orange,jade,banner,blue13][(i+z)%4])
m.rect((0,-1.29,.082),(16.2,3.18,.207),paving)
place(m,'小卖部 · 织物篷与饮品柜',SHOP,P)
# No legible sign in the shop references. Keep the fascia unlettered.
m=Mesh()
m.rect((-7.2,41,.013),(14,18,.08),turf[0])
m.rect((-24.6,70,.405),(4.26,25,.84),granite,M.Rotation(.06,3,'X'))
m.rect((-24.6,83.7,1.03),(4.26,2.47,.318),granite)
for i in range(5):
    m.rect((-24.6,85.21+i*.42,.465-i*.105),(4.26,.435,1.12-i*.21),granite)
place(m,'草地与缓坡',SHOP)
# Exterior colour and fittings on the kiosk, independent of the promenade architecture.
m=Mesh()
mk15=solid('小卖部 · 墨绿喷粉踢脚','314640',.45,.32)
lt15=solid('小卖部 · 乳白线灯','e7ebdd',.25,emit=('ffecc8',4.62,.39))
for z in [.227,2.51,3.099]:
    m.rect((0,-.147,z),(15.44,.097,.054),mk15)
for x in (-5.42,-3.54,-1.655,1.655,3.54,5.42):
    m.rect((x,-.201,1.309),(.211,.041,.125),lt15)
for x in [-1.,1.]:
    m.rect((x*.119,-.277,1.177),(.036,.047,.622),rail15)
    m.rect((x*.588,-.151,.079),(1.147,.156,.108),anchor15)
    m.rect((x*8.017,3.961,1.629),(.122,7.961,.034),post15)
    for i in range(7):
        m.rect((x*8.02,.899+i*1.102,1.67),(.066,.017,3.344),low15)
    for i in range(9):
        y=.721+i*.815
        m.rect((x*8.058,y,2.758),(.086,.591,.712),screen15)
        m.rect((x*8.127,y,2.391),(.157,.636,.048),side)
    m.rect((x*6,-1.284,.28),(.91,.051,.143),slit)
    m.rect((x*6,-1.277,1.921),(1.16,.057,.159),pilot)
    m.rect((x*6+.535,-1.315,.465),(.176,.058,.069),pilot)
    for i in range(4):
        y=-1.746
        m.rect((x*(.51+i*2.2),y,3.222),(1.134,.065,.051),lt15)
for x in (-7.9,-3.,3.,7.88):
    m.cyl((x,-2.262,2.294),(x,-.158,3.488),.021,mk15,8)
    m.cyl((x,-2.25,.052),(x,-2.25,.253),.094,post15,10)
for j in range(26):
    m.rect((-7.969+j*.63,-1.495,.191),(.011,2.608,.015),slat15)
place(m,'小卖部 · 金属窗边与店面细节',SHOP,P)
