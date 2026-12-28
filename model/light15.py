# Per-camera conditions for the offline exterior reference study.
sc.name='红岭中学 · 艺体中心与看台 v0.15'
sc.timeline_markers[2].name='看台柔光'
sc.timeline_markers[3].name='金色傍晚'
keys14(sun,'rotation_euler',[lightdir14(d) for d in [(31,-58,89),(-18,44,64),(47,-29,83),(77,8,21)]])
keys14(sun.data,'energy',[.05,4.19,2.31,3.87])
keys14(sun.data,'color',[col(s)[:3] for s in ['fff3eb','fff6e1','fff7ef','ffd99c']])
keys14(sun.data,'angle',[radians(a) for a in [4.3,6.3,19.4,4.8]])
keys14(ambient.inputs[2],'default_value',[(.19,.221,.327,1),(.647,.728,.941,1),(.976,1.027,1.16,1),(.492,.546,.609,1)])
keys14(sc.view_settings,'exposure',[.198,.062,.355,.329])
keys14(soft14.data,'energy',[0,133,835,220])
for i,el in enumerate(day.color_ramp.elements):
    daylight=col(['fafafa','c3daee','97bce0','5385c4'][i])
    keys14(el,'color',[daylight,daylight,col(['ffffff','d7e3e9','ccd6dc','bcc9d2'][i]),[(3.03,1.49,.88,1),(1.66,1.06,.811,1),(.582,.633,.807,1),(.26,.342,.44,1)][i]])
keys14(hm.inputs[1],'default_value',[.129,.069,.062,.067])
