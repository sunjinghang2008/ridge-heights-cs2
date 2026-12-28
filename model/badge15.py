# A single untreated 640 px JPEG is packed in both files. The square artwork
# fills the circular face. The lettering and the date are part of the artwork.
crestX,crestZ,crestR=.368,5.756,1.137
crestSource="https://zkzy-prod.oss-cn-shenzhen.aliyuncs.com/school/logo/71870a371ca3d08f91d945ea15693dd1.jpg"
crestCheck="https://hlzx.szftedu.cn/images/hlzx2023_logo_pc.png"
def mount_crest15():
    import hashlib
    art=OUT/'emblem1.jpg'
    digest=hashlib.sha256(art.read_bytes()).hexdigest()
    assert digest=='1c035eef75f944b72c0725b9eca85a8393cce14cd2bc6b51b2aed89c8bae9ec3'
    img=bpy.data.images.load(str(art))
    assert tuple(img.size)==(640,640)
    img.name="红岭教育集团 · 1981.jpg"
    img.pack()
    img.filepath="//Hongling-1981.jpg"
    img['原图']=crestSource
    img['官网核对']=crestCheck
    img['SHA256']=digest
    mat=solid('红岭教育集团 · 原图校徽','77221f',.64)
    nt=mat.node_tree
    n=node(nt,'ShaderNodeTexImage',(-362,218),'校徽  ·  原图 640 × 640')
    n.image=img
    n.extension='EXTEND'
    n.interpolation='Linear'
    link(nt,n,'Color',nt.nodes.get('Principled BSDF'),'Base Color')
    nt.nodes.active=n
    backing=Mesh()
    brd=solid('校徽 · 釉白底板','edeae6',.56)
    backing.cyl((crestX,6.17,crestZ),(crestX,6.124,crestZ),crestR+.003,brd,192)
    place(backing,'主席台 · 校徽底板',TST,t15)
    face=Mesh();cnt=192
    face.v=[(crestX,6.119,crestZ)]
    face.v.extend((crestX+crestR*cos(tau*j/cnt),6.119,crestZ+crestR*sin(tau*j/cnt)) for j in range(cnt))
    for j in range(cnt):face.poly((0,j+1,(j+1)%cnt+1),mat)
    ob=place(face,'主席台 · 红岭中学校徽',TST,t15)
    uv=ob.data.uv_layers.new(name='校徽 UV')
    for l in ob.data.loops:
        x,y,z=ob.data.vertices[l.vertex_index].co
        uv.data[l.index].uv=(.5+.5*(x-crestX)/crestR,.5+.5*(z-crestZ)/crestR)
    ob['图案']='红岭教育集团 · SHENZHEN HONGLING EDUCATION GROUP · 1981'
    ob['原图']=crestSource
    ob['核对']=crestCheck
    return mat
badgeMat=mount_crest15()
# The round mark in photograph 01 is too small to verify the letters. This
# secondary, smaller mounting uses the same supplied artwork as the podium.
artCX,artCY,artCZ,artCR=57.73,-.051,6.57,.545
def second_crest15():
    front=bpy.data.objects['主席台 · 红岭中学校徽']
    m=front.data.copy()
    m.name='艺体中心 · 红岭中学校徽'
    m.transform(M.Translation((artCX,artCY,artCZ))@M.Scale(artCR/crestR,4)@M.Translation((-crestX,-6.119,-crestZ)))
    m.update()
    ob=bpy.data.objects.new(m.name,m);SPT.objects.link(ob);ob.matrix_world=s15
    ob['图案']=front['图案'];ob['原图']=crestSource
    ob['说明']='参考照片中红字一侧可见小圆标，细字不清。此处推定为相同的校徽。'
    back=Mesh()
    back.cyl((artCX,.007,artCZ),(artCX,artCY+.002,artCZ),artCR+.001,bpy.data.materials['校徽 · 釉白底板'],192)
    for j in range(4):
        a=tau*(j+.5)/4
        x=artCX+.365*cos(a);z=artCZ+.365*sin(a)
        back.cyl((x,.129,z),(x,.001,z),.024,anchor15,10)
    place(back,'艺体中心 · 校徽底板与固定柱',SPT,s15)
second_crest15()
