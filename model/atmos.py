world=bpy.data.worlds.new('云岭  ·  双时段天空')
sc.world=world;world.use_nodes=True
nt=world.node_tree;nt.nodes.clear()
wo=node(nt,'ShaderNodeOutputWorld',(1350,180))
bg=node(nt,'ShaderNodeBackground',(1120,180))
skyco=node(nt,'ShaderNodeTexCoord',(-1380,270))
vc=node(nt,'ShaderNodeSeparateXYZ',(-1140,525));link(nt,skyco,'Generated',vc,'Vector')
def ramp(n,i,stops,here):
    r=node(nt,'ShaderNodeValToRGB',here)
    for j,(a,c) in enumerate(stops):
        el=r.color_ramp.elements[j] if j<2 else r.color_ramp.elements.new(a)
        el.position=a;el.color=col(c)
    r.color_ramp.interpolation='EASE'
    link(nt,n,i,r,0)
    return r
night=ramp(vc,'Z',[(0,'564542'),(.23,'373135'),(.50,'1c1f29'),(.83,'0e1727')],(-871,830))
day=ramp(vc,'Z',[(0,'64b6f2'),(.22,'63b8fe'),(.49,'408de8'),(.9,'3b70c1')],(-874,538))
# Perspective noise layers to avoid a uniform sky dome.
fac=node(nt,'ShaderNodeMath',(-1130,176));fac.operation='MAXIMUM';link(nt,vc,'Z',fac,0);fac.inputs[1].default_value=.032
fadd=node(nt,'ShaderNodeMath',(-975,42));fadd.operation='ADD';link(nt,fac,0,fadd,0);fadd.inputs[1].default_value=.18
fc=node(nt,'ShaderNodeMath',(-792,74));fc.operation='DIVIDE';fc.inputs[0].default_value=1.4;link(nt,fadd,0,fc,1)
sv=node(nt,'ShaderNodeVectorMath',(-639,-82));sv.operation='SCALE';link(nt,skyco,'Generated',sv,0);link(nt,fc,0,sv,'Scale')
off=node(nt,'ShaderNodeVectorMath',(-432,-74));off.operation='ADD';link(nt,sv,0,off,0);off.inputs[1].default_value=(-.46,2.78,5.36)
cloud=node(nt,'ShaderNodeTexNoise',(-233,-56))
cloud.inputs['Scale'].default_value=1.68;cloud.inputs['Detail'].default_value=8.0;cloud.inputs['Roughness'].default_value=.64;cloud.inputs['Distortion'].default_value=.17
link(nt,off,0,cloud,0)
c=ramp(cloud,'Fac',[(.565,'000000'),(.601,'111111'),(.685,'636363'),(.763,'bbbbbb')],(7,-47))
ncloud=node(nt,'ShaderNodeMixRGB',(287,790));link(nt,c,0,ncloud,0);link(nt,night,0,ncloud,1);ncloud.inputs[2].default_value=col('453c3b')
dcloud=node(nt,'ShaderNodeMixRGB',(291,497));link(nt,c,0,dcloud,0);link(nt,day,0,dcloud,1);dcloud.inputs[2].default_value=col((1.7,1.76,1.84,1.0))
main=node(nt,'ShaderNodeMixRGB',(555,635));link(nt,ncloud,0,main,1);link(nt,dcloud,0,main,2);tween(main.inputs[0],'default_value',0.,1.)
ambient=node(nt,'ShaderNodeMixRGB',(540,143));ambient.inputs[1].default_value=(.106,.137,.216,1);ambient.inputs[2].default_value=(.206,.276,.395,1);tween(ambient.inputs[0],'default_value',0.,1.)
depth=node(nt,'ShaderNodeLightPath',(243,225))
mux=node(nt,'ShaderNodeMixRGB',(853,288))
link(nt,depth,'Is Diffuse Ray',mux,0);link(nt,main,0,mux,1);link(nt,ambient,0,mux,2)
link(nt,mux,0,bg,'Color');link(nt,bg,0,wo,'Surface')
sun=lamp('西南日光',(73,82,74),.026,'fff9ef','SUN',3.1,(0,0,0),day=7.52)
moon=lamp('冷色天光',(-46,-33,32),.24,'afcfff','SUN',10,(0,0,0))
lamp('城市反射',(53,66,48),4900,'bccee6','AREA',(34,34),(24,93,23))
lamp('场内漫射补光',(-18,42,15),791,'fae4c8','AREA',(23,19),(27,90,6))
tween(sc.view_settings,'exposure',.23,-.14)
sc.use_nodes=True
ct=sc.node_tree;ct.nodes.clear()
lay=node(ct,'CompositorNodeRLayers',(-520,175))
gl=node(ct,'CompositorNodeGlare',(-270,176),'灯晕  ·  Local bloom')
gl.glare_type='FOG_GLOW';gl.quality='HIGH'
def sock(n,key,val):
    if n.inputs.get(key):n.inputs[key].default_value=val
sock(gl,'Threshold',1.0);sock(gl,'Size',.55);sock(gl,'Strength',.96)
sock(gl,'Smoothness',.28)
if gl.inputs.get('Strength'):tween(gl.inputs['Strength'],'default_value',.42,.052)
else:gl.threshold=.9;gl.size=7
link(ct,lay,'Image',gl,'Image')
cp=node(ct,'CompositorNodeComposite',(194,185));link(ct,gl,'Image',cp,'Image')
print('GLOW',[(i.name,str(i.default_value)[:15]) for i in gl.inputs],flush=True)

# Very thin depth haze independent of sky, tuned separately for the daytime review and night plate.
sc.view_layers[0].use_pass_mist=True
ws=world.mist_settings
ws.start=12;ws.depth=948;ws.falloff='LINEAR'
bpy.context.view_layer.update()
lay.location=(-1030,315)
mask=node(ct,'CompositorNodeValToRGB',(-813,-58),'距离衰减')
a=mask.color_ramp
a.interpolation='LINEAR'
a.elements[0].position=0.;a.elements[0].color=(0,0,0,1)
a.elements[1].position=1.;a.elements[1].color=(0,0,0,1)
for x,y in ((.02,.035),(.059,.177),(.133,.537),(.305,.92),(.545,1.271),(.795,1.71),(.9999,1.94)):
    el=a.elements.new(x);el.color=(y,y,y,1)
link(ct,lay,'Mist',mask,0)
hm=node(ct,'CompositorNodeMath',(-484,-30));hm.operation='MULTIPLY'
tween(hm.inputs[1],'default_value',.26,.093)
link(ct,mask,0,hm,0)
mix=node(ct,'CompositorNodeMixRGB',(-385,360),'空气透视')
tween(mix.inputs[2],'default_value',(.084,.115,.19,1),(.46,.598,.765,1))
link(ct,lay,'Image',mix,1);link(ct,hm,0,mix,0)
link(ct,mix,0,gl,'Image')
gl.location=(-55,290);cp.location=(240,285)
# Diffuse, broad cloud bank below a cleaner sky in the dark hours.
maskN=ramp(vc,'Z',[(.0,'ffffff'),(.16,'ffffff'),(.273,'fafafa'),(.54,'0d0d0d'),(.78,'020202')],(-84,965))
blendN=node(nt,'ShaderNodeMath',(114,933));blendN.operation='MULTIPLY'
link(nt,maskN,0,blendN,0);link(nt,c,0,blendN,1);link(nt,blendN,0,ncloud,0)
ncloud.inputs[2].default_value=col('886581')
for e,cv in zip(night.color_ramp.elements,['ffa786','526897','274270','101f3f']):e.color=col(cv)
