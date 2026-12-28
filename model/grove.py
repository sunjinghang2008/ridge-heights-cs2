runfile('flora')
runfile('ridge')
for j,(x,y,h,r) in enumerate([(83,25,13,6),(96,27,16,7),(113,50,12,5),(123,49,11,5),(-12,32.05,9.32,4.31),(-2.69,33.95,7.09,3.22),(-10,54,8,4.7),(-32,68,11,4.481),(-30,113,15,5),(-30,151,14,6),(-16.4,193,13.4,6.1),(-10.4,193,11.1,5.31),(11.4,212.2,11.78,6.31),(17.45,213.7,10.72,5.74),(6.8,208.6,10.12,5.38)]):
    tree(x,y,h,r,j,.04,j in (10,11,12,13,14))
for x,y in [(-7,55),(-25,110),(-26,134),(-26,159),(-9,31),(87,24),(120,51)]:
    for i in range(13):
        for j in range(4):
            p=V((x-3.56+i*.57+rand.uniform(-.1,.1),y+j*.61+rand.uniform(-.1,.1),.61+.1*cos(i*.41)))
            s=rand.uniform(.73,1.14)
            spawn(bushdata,lambda:proto(1,True),p,(s*1.16,s,.92*s),rand.uniform(0,tau),GREEN,'海桐篱')
for i in range(4):
    m=Mesh()
    def rise(x,y):
        if i==1:return -.54+max(0,y-10)*(.101+.174*exp(-((x-33)/54)**2)+.021*cos(x*.051))
        if i==2:return -.4+max(0,y-4)*(.621+.319*exp(-((x-12)/97)**2)+.049*cos(x*.069)+.015*sin(x*.16)-.304*exp(-((x-123)/46)**2))+.86*cos(y*.22)*sin(x*.19)
        return max(0,y-20)*(.39+.18*sin(x*.031+i)+.115*cos(.057*x+1.63*i)+.02*cos(x*.61))-.38
    def pt(x,y,z):return [(x,-46-y,z),(185+y,x,z),(x,274+y,z),(-53-y,x,z)][i]
    for k in range(19):
        for j in range(73):
            x=-170+j*7;y=k*7
            m.v.append(pt(x,y,rise(x,y)))
            if j*k:
                t=len(m.v)-1;m.poly((t-74,t-73,t,t-1),hillmat,True)
            if k<17 or (j+k)%2==0:
                x+=rf.uniform(-3,3);y+=rf.uniform(-3,3)
                s=rf.uniform(1.03,1.56) if i==2 else rf.uniform(1.27,2.045)
                if i==1:s*=.31
                if i==0 or i==3:s*=.819
                if i==2 and x<66:s*=.729
                thicket(*pt(x,y,rise(x,y)-.4),s,s,s*1.23)
    m.make('山坡 '+str(i),HILL,False)
for i in range(113):
    x=rf.uniform(59,107);y=rf.uniform(-37,17)
    if x<79:y=min(y,-12+cos(x*.294)*1.192)
    s=rf.uniform(.63,1.03);thicket(x,y,-.2,s,s,1.2*s)
for i in range(275):
    x=rf.uniform(85,151);y=rf.uniform(-20,66)
    if (x<99 and y>26) or (x<160 and y>49):continue
    s=rf.uniform(.911,1.41);thicket(x,y,-.23,s,s,s*1.2)
for i in range(110):
    x=rf.uniform(-40,-29);y=rf.uniform(-2,190)
    s=rf.uniform(1.13,1.78);thicket(x,y,-.32,s,s,s*1.19)
for i,(x,y,h,H,wi) in enumerate(roofTrees15):
    wp=s15@V((x,y,0));tree(wp.x,wp.y,H,wi,31+i,h,False)
for j in range(110):
    x=rf.uniform(143,152);y=rf.uniform(219,270)
    s=rf.uniform(1.39,2.14)
    thicket(x,y,-.61,s,s,s)



for j in range(1487):
    x=rf.uniform(-121,198);y=rf.uniform(18,126)
    z=-.4+max(0,y-4)*(.621+.319*exp(-((x-12)/97)**2)+.049*cos(x*.069)+.015*sin(x*.16)-.304*exp(-((x-123)/46)**2))+.86*cos(y*.22)*sin(x*.19)
    q=rf.uniform(.53,1.17)
    thicket(x,274+y,z-.22,q*1.34,q*1.45,q*1.046)
for i in range(127):
    x=rf.uniform(-38,-18.3);y=rf.uniform(166,193.25)
    s=rf.uniform(1.17,1.9)
    thicket(x,y,-.25,s,s,s)







# Leafy shrubs break the edge of the wing end walls. No intrusion into the runners' lanes.
for sign15 in (-1,1):
    for j in range(3):
        for i in range(23):
            for tt in (-.31,.29):
                x=sign15*(39.62+j*1.28+tt);y=.013+j*.82+i*.342;z=.85+.4*j
                p=t15@V((x,y,z));v=rand.uniform(.82,1.063)
                spawn(bushdata,lambda:proto(1,True),p,(v*.94,v,v*1.02),rand.uniform(0,6.28),GREEN,'看台 · 雀舌黄杨')
