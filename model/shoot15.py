ref15=json.loads((ROOT/'lens15.json').read_text(encoding='utf8'))
shots={}
def record(k,cam,fr,w=2520,h=1680):
    shots[k]=(cam,fr,'%02d_'%(len(shots)+1)+k,w,h)
    return cam
def comp(k,n,fr=2):
    dat=ref15[k]
    W,H=dat['size'];f,cx,cy=dat['lens']
    cam=camera(n,dat['loc'],lens=f*36/W)
    cam.rotation_euler=M([dat['orientation'][0],dat['orientation'][1],[-c for c in dat['orientation'][2]]]).transposed().to_euler()
    cam.data.shift_x=(W/2-cx)/W;cam.data.shift_y=(cy-H/2)/W
    cam.data.clip_start=dat['clip'];cam['画幅']=' × '.join(str(j) for j in dat['out']);cam['光照']=fr
    return record(k,cam,fr,*dat['out'])
hero=comp('Steps','A　艺体中心外梯')
comp('Seats','B　弯道看观众席',3)
comp('Stage','C　主席台正面',3)
comp('Curve','D　弧面和银色栏杆')
comp('Roof','E　屋顶交错球场')
comp('Mesh','F　白桁架球场')
comp('Dusk','G　艺体中心斜阳',4)
comp('Wide','H　从草地看外立面')
dayView=camera('I　看台与主席台',(52,114.86,8.011),(-6,123,6.963),22.64)
record('Canopy',dayView,3)
record('Lights',dayView,1)
dayWall=camera('J　石笼斜阳',(18,160.96,7.4),(102.97,126.13,7.31),22.56)
record('Field',dayWall,2)
record('Night',dayWall,1)
record('Detail',camera('K　银色栏杆与外梯',(89.71,130.71,11.031),(98.5,124.55,8.853),28.85),2)
record('Inside',camera('L　棚下桁架',(-10.11,91,5.98),(-3.91,119,6.658),19.2),3)
comp('Loge','M　从棚下看弯道',3)
record('Dorm',camera('N　砖红色翼墙与晾台',(31,210.5,14.45),(24.68,229,14.7),49),3)
record('Dining',camera('O　食堂外墙与花池',(41,214.2,5.81),(29,229.8,4.74),20.4,shift=.031),3)
def context_camera15():
    T=campus_turn
    lens=json.loads((ROOT/'lens11.json').read_text(encoding='utf8'))
    f,p,ro,az,cx,cy,xx,yy,h,*_=lens["v"]
    R0=M.Rotation(pi*.5,3,'Z')
    eye=V((68.25+4.49,middle+2.08,0))+R0@V((xx,yy,h))
    sight=T.to_3x3()@R0@M([lens['cam'][0],lens['cam'][1],[-a for a in lens['cam'][2]]]).transposed()
    cm=camera('P　栖梧阁弧墙与金属收边',T@eye,lens=f*36/910)
    cm.rotation_euler=sight.to_euler();cm.data.shift_x=(455-cx)/910;cm.data.shift_y=(cy-455)/910+.102
    cm.data.clip_start=3.78
    record('Qiwu',cm,2,2304,2304)
    def tc(k,n,p,q,l,sh):
        record(k,camera(n,T@V(p),T@V(q),l,shift=sh),2)
    tc('Towers','Q　博学楼与栖梧阁',(106,125.4,28.7),(39,6,34.18),31.8,.023)
    tc('Rails','R　博学楼露台与栏杆',(77,34.81,26.1),(52.1,10.,23.62),39.53,.037)
context_camera15()
record('Shop',camera('S　林畔小卖部',(7,65,3),(-14,43,3.1),34),2)
record('Ribbon',camera('T　弧形步道与蓝灰色扁钢',(71.51,218.16,2.289),(82.388,209.28,2.601),23.53),2)
record('Crest',camera('U　主席台校徽',t15@V((crestX,-.91,crestZ+.08)),t15@V((crestX,6.119,crestZ)),56.9),3,2304,1536)
def arts_cue15(key,name,eye,at,f,fr=2):
    return record(key,camera(name,s15@V(eye),s15@V(at),f),fr,2520,1680)
arts_cue15('Plaque','V　艺体中心石墙小校徽',(55.07,-3.36,6.106),(57.81,-.035,6.558),62.85)
record('Stand',camera('W　看台文字',t15@V((.335,-68.89,11.45)),t15@V((.335,2.68,4.47)),34.1,shift=-.09),3,3234,1815)
record('BridgeText',camera('X　连廊横幅',campus_turn@V((61.38,middle+28.08,46.915)),campus_turn@V((60.945,middle+2.2,50.063)),52.9),2,2800,1575)
unknown=set(arg)-set(shots)-{'hi','draft','all','publish'}
if unknown or not arg:
    raise ValueError(f'Use -- publish or -- draft Stage. Unknown: {sorted(unknown)}. Cameras: {list(shots)}')
sc.cycles.adaptive_threshold=.014 if 'hi' in arg else .038
for k,(cam,fr,n,w,h) in shots.items():
    if k not in arg and 'all' not in arg:continue
    sc.camera=cam;sc.frame_set(fr)
    sc.render.resolution_x=w;sc.render.resolution_y=h
    sc.render.resolution_percentage=100 if 'hi' in arg else (37 if w<2500 else 32)
    sc.cycles.samples=(56 if k in ('Curve','Mesh','Stage','Roof','Detail','Ribbon','Loge','Plaque','Stand','BridgeText') else 46 if fr!=1 else 51) if 'hi' in arg else 6
    sc.render.filepath=str(OUT/((n if 'hi' in arg else 'draft'+k)+'.png'))
    print('SHOT',n,flush=True)
    bpy.ops.render.render(write_still=True)
if 'publish' in arg:runfile('publish')
