# stadium-facing details; keep the track proper clear
m=Mesh()
def arcPt(t,r,z):
    return (46+r*cos(t),172+r*sin(t),z)
def band(m,a,b,r,q,h,t,mat):
    m.patch([arcPt(a,r,h),arcPt(a,q,h),arcPt(b,q,h),arcPt(b,r,h)],mat)
    m.patch([arcPt(a,r,t),arcPt(a,r,h),arcPt(b,r,h),arcPt(b,r,t)],mat)
    m.patch([arcPt(a,q,t),arcPt(b,q,t),arcPt(b,q,h),arcPt(a,q,h)],mat)
for j in range(232):
    a=j*pi/232;b=(j+1)*pi/232
    # Small extensions of the cast terraces at the end of the running track
    band(m,a,b,47.63,53.47,-.017,-.066,road14)
    if .34<a<2.35:band(m,a,b,53.47,59.19,-.023,-.06,road14)
    if 1.52<a<2.19:
        for i in range(5):
            r=48.2+.684*i
            z=.29+i*.287
            band(m,a,b,r,r+.69,z,0,stone14)
            band(m,a,b,r,r+.108,z+.023,z-.036,bal14)
        if j%18<16:
            band(m,a,b,51.6,51.91,1.98,0,bal14)
    elif 1.075<a<1.52:
        for i in range(3):
            r=48.35+i*.709
            z=.25+.241*i
            band(m,a,b,r,r+.718,z,-.04,panel)
    if 1.10<a<1.44:
        for i in range(3):
            m.cyl(arcPt(a+i*(b-a)/3,48.1,.04),arcPt(a+i*(b-a)/3,48.1,1.1),.011,rails,6)
        for z in [.23,.83,1.12]:m.cyl(arcPt(a,48.1,z),arcPt(b,48.1,z),.024,rails,7)
    if 2.64<a<3.14:
        for i in range(7):
            r=48.51+.75*i
            z=.276+i*.33
            band(m,a,b,r,r+.758,z,-.04,bal14)
            if j%16>1:band(m,a,b,r+.04,r+.71,z+.12,z,blue13 if i%3!=0 else cold[0])
    if 2.664<a<3.14:
        band(m,a,b,53.722,54.293,2.98,0,ivory14)
place(m,'弯道 · 露天坐阶与场外铺装',SPORTS)
