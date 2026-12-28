# Curved precast seating along the outer apron, off the running surface.
# Stepped cut ends, a narrow drip and spaced expansion joints.
def plinth14_detail():
    m=Mesh()
    concrete=solid('坐阶 · 细骨料浅灰混凝土','c8c8c6',.78,bump=(40,.18,.012),stain=(1.33,'959499'))
    nosing=solid('坐阶 · 暗缝','76777a',.84)
    def curved(a,b,ro,ri,z):
        if ro-ri < .002:return
        ri-=.18;ro-=.18
        for angle in (a,b):
            p=[arcPt(angle,r,h) for r,h in ((ri,-.023),(ro,-.023),(ro,z),(ri,z))]
            m.patch(p if angle==a else p[::-1],concrete)
        slices=round((b-a)*310)
        for j in range(slices):
            t=a+(b-a)*j/slices
            u=a+(b-a)*(j+1)/slices
            band(m,t,u,ri,ro,z,-.026,concrete)
            band(m,t,u,ro+.001,ro+.005,z-.052,z-.064,nosing)
            if j%10==8:
                m.patch([arcPt(t,ri,z+.001),arcPt(t,ro,z+.001),arcPt(t+.00019,ro,z+.001),arcPt(t+.00019,ri,z+.001)],nosing)
    curved(1.329,1.515,54.64,54.015,.47)
    curved(1.329,1.359,54.015,53.531,.47)
    curved(1.329,1.359,53.531,53.046,.295)
    curved(1.329,1.359,53.046,52.507,.144)
    curved(1.359,1.515,54.015,53.225,.326)
    curved(1.359,1.515,53.225,52.442,.164)
    place(m,'弯道 · 预制浅灰坐阶',SPORTS)
plinth14_detail()
