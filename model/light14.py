sc.frame_end=4
sc.timeline_markers.new('山墙斜光',frame=3)
sc.timeline_markers.new('食堂夕照',frame=4)
def keys14(o,field,L):
    for a,b in enumerate(L):
        setattr(o,field,b);o.keyframe_insert(data_path=field,frame=a+1)
def lightdir14(d):return (-V(d)).to_track_quat('-Z','Y').to_euler()
keys14(sun,'rotation_euler',[lightdir14(d) for d in [(-40,-47,73),(-29,-69,96),(52,-70,21.5),(76,-54,16)]])
keys14(sun.data,'energy',[.026,5.94,18.12,4.23])
keys14(sun.data,'color',[col(s)[:3] for s in ['fffeec','fffcf3','ffb940','ffd480']])
keys14(sun.data,'angle',[radians(a) for a in [3.1,6,1.97,3.4]])
keys14(ambient.inputs[2],'default_value',[(.206,.276,.395,1),(.489,.55,.622,1),(.173,.186,.24,1),(.56,.583,.602,1)])
for i,el in enumerate(day.color_ramp.elements):
    el.color=col(['dde9f0','a5c8e4','7da6cd','5079bc'][i])
for el,v in zip(c.color_ramp.elements,[.445,.515,.581,.651]):el.position=v
keys14(sc.view_settings,'exposure',[.29,.205,.754,.496])


# Low sky at dusk. Sunlight changes between views without changing geometry.
for ii,el in enumerate(day.color_ramp.elements):
    cc=el.color[:]
    keys14(el,'color',[cc,cc,col(['ffe6bd','fce7d7','abccec','86a4c0'][ii]),[(7.38,4.28,1.29,1),(2.68,1.75,.924,1),(.632,.724,.816,1),(.26,.342,.44,1)][ii]])
soft14=lamp('外墙柔光',(66,189,17.1),0,'eee1d7','AREA',(26,12),(92,213,8))
keys14(soft14.data,'energy',[0,400,0,4170])
keys14(hm.inputs[1],'default_value',[.175,.051,.033,.054])



for i in range(4):
    p=all14[i]@V((0,-6,6.35))
    q=all14[i]@V((0,1.15,3.08))
    lamp('餐厅外漫射',p,620,'ffd4a5','AREA',(8.06,4),q,day=177)
    p=all14[i]@V((0,14,24.5))
    q=all14[i]@V((0,20,15.08))
    lamp('阳台暖光',p,430,'ffefc7','AREA',(12.02,6.64),q,day=303)
