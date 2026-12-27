// Engine-free tick simulation for ridge_lift.js. No live map or Steam required.
const fs=require("node:fs"), vm=require("node:vm"), path=require("node:path");
const assert=require("node:assert/strict");
const source=fs.readFileSync(path.join(__dirname,"../content/csgo_addons/ridge_heights_n/maps/scripts/ridge_lift.js"),"utf8");
const u=39.3701, f=[.02,...Array.from({length:16},(_,i)=>4.85+i*3.55)], dt=1/64;
const levels={LiftA:f, LiftB:f, LiftC:[.02,4.85,8.40,13.57,16.90,19.98,23.06,26.15,29.70,33.25,36.80,40.35,43.90]};
const vec=(x,y,z)=>({x:x*u,y:y*u,z:z*u});
const dx={LiftA:0,LiftB:0,LiftC:18.04}, floors={LiftA:17,LiftB:17,LiftC:13};
const cy={LiftA:-52,LiftB:-56,LiftC:-49}, name=(car,i,left=true)=>car+"_"+(left?"L":"R")+String(i+1).padStart(2,"0");
const apiPath=process.env.CS2_POINT_SCRIPT;
if(apiPath) {
  const api=fs.readFileSync(apiPath,"utf8");
  for(const [,m] of source.matchAll(/\.(\w+)\(/g)){
    if(!/^[A-Z]/.test(m))continue;
    assert(api.includes(m+"(")||api.includes(m+"<"),m+" missing in local point_script.d.ts");
  }
  assert.match(api,/USE\s*=\s*1\s*<<\s*7/);
  console.log("Checked method names against local Valve point_script.d.ts");
}
assert(!source.match(/Command\(|SetConvar\(|SetMoveType\(|TakeDamage\(/));
function simulation(){
    let now=0, next=0, think, activate, round, reload;
    const entities={},players=[],events=[];
    class Mover {
        constructor(tag,car,pos,axis,distance,speed,n=-1) {
            this.tag=tag;this.car=car;this.pos=pos;this.axis=axis;
            this.base=pos[axis];this.d=distance*u;this.speed=speed;
            this.goal=this.base;this.velocity=0;this.n=n;this.ok=true;this.lock=false;
            entities[tag]=this;
        }
        GetAbsOrigin(){return this.pos}
        GetAbsVelocity(){return {x:0,y:0,z:0,[this.axis]:this.velocity}}
        IsValid(){return this.ok}
        FireInput({input,value}){
            let frac;
            if (this.axis==="z") {
                if(input==="SetSpeed") {
                    assert.equal(this.velocity,0, "unexpected speed change in motion");
                    assert(value===126 || value===64);
                    this.speed=value;
                    events.push({tag:this.tag,input,value,now});
                    return;
                }
                assert.equal(input,"SetPosition");
                assert(typeof value==="string" && Number(value)>=0 && Number(value)<=1);
                frac=Number(value);
                assert.equal(this.speed,this.base+frac*this.d<this.pos.z ? 64 : 126);
                for(const e of Object.values(entities))
                    if(e.car===this.car && e.n>=0)assert(Math.abs(e.pos.y-e.base)<.71,"motion without locked doors");
            } else {
                assert(["Open","Close"].includes(input));frac=+(input==="Open");
                if(frac){
                    const car=entities[this.car];
                    assert(Math.abs(car.pos.z/u-levels[this.car][this.n]-.125)<.00001 && car.velocity===0,"opening between floors");
                }
            }
            events.push({tag:this.tag,input,value,now});
            this.goal=this.base+frac*this.d;
        }
        step(){
            const off=this.goal-this.pos[this.axis];
            const shift=this.lock?0:Math.min(Math.abs(off),this.speed*dt)*Math.sign(off);
            if(this.axis==="z")assert(shift>=-1,"downward step exceeds 1 unit");
            this.pos[this.axis]+=shift;
            this.velocity=Math.abs(this.pos[this.axis]-this.goal)<1e-5?0:shift/dt;
        }
    }
    for(const [tag,y] of Object.entries(cy)){
        new Mover(tag,tag,vec(80.96+dx[tag],y,.145),"z",tag==="LiftC"?43.88:58.08,126);
        levels[tag].forEach((z,n)=>{
            new Mover(name(tag,n),tag,vec(82.334+dx[tag],y-.345,z+1.26),"y",-.69,34,n);
            new Mover(name(tag,n,false),tag,vec(82.334+dx[tag],y+.345,z+1.26),"y",.69,34,n);
        })
    }
    class Pawn {
        constructor(tag,n=0){this.tag=tag;this.hall(n);this.use=false;this.angle={pitch:0,yaw:0};this.rescues=0;players.push(this)}
        hall(n){this.ride=false;this.pos=vec(83.18+dx[this.tag],cy[this.tag],levels[this.tag][n])}
        enter(){this.ride=true;this.pos=vec(81.1+dx[this.tag],cy[this.tag],entities[this.tag].pos.z/u)}
        aim(n){
            const x=79.817+dx[this.tag]-this.pos.x/u;
            const y=cy[this.tag]+(n%3-1)*.37-this.pos.y/u;
            const z=.695+Math.floor(n/3)*.23-1.625;
            this.angle={yaw:Math.atan2(y,x)*180/Math.PI,pitch:-Math.atan2(z,Math.hypot(x,y))*180/Math.PI};
        }
        IsValid(){return true}
        IsAlive(){return true}
        GetMoveType(){return this.ghost?4:1}
        GetPlayerPawn(){return this}
        GetAbsOrigin(){return this.pos}
        GetEyeAngles(){return this.angle}
        GetEyePosition(){return {...this.pos,z:this.pos.z+1.625*u}}
        WasInputJustPressed(button){assert.equal(button,128);return this.use}
        Teleport({position}){this.pos=position;this.ride=false;this.rescues++}
        press(){this.use=true;step();this.use=false}
    }
    const Instance={
        OnActivate:fn=>activate=fn,OnScriptReload:o=>reload=o.after,OnRoundStart:fn=>round=fn,
        GetAllPlayerControllers:()=>players,SetThink:fn=>think=fn,SetNextThink:t=>next=t,
        GetGameTime:()=>now
    };
    const context=vm.createContext({Instance,Entities:{FindByName:n=>entities[n]?.ok?[entities[n]]:[]},
        Console:{Log:()=>{}},CSInputs:{USE:128},CSMoveType:{WALK:1,NOCLIP:4}});
    const lifts=vm.runInContext(source.replace(/^import .*;$/m,"")+"\nlifts;",context);
    function step(){
        now+=dt;
        for(const e of Object.values(entities))e.step();
        for(const p of players)if(p.ride)p.pos.z=entities[p.tag].pos.z;
        assert(next<=now+.0001,"missed USE tick");
        next=Infinity;think();
    }
    function wait(sec){for(let t=0;t<sec;t+=dt)step()}
    function until(pred,limit=45){
        for(let t=0;t<limit;t+=dt){if(pred())return;step()}
        assert.fail("timeout "+JSON.stringify(lifts.map(l=>[l.name,l.mode,l.floor,l.goal,l.queue,l.z])));
    }
    function opened(car,n){return ()=>car.mode==="open" && car.floor===n}
    activate();step();
    assert(lifts.every(l=>l.ready));
    assert.equal(lifts.length,3);
    assert.equal(Object.keys(entities).length,97);
    for(const l of lifts)assert.equal(l.doors.length,floors[l.name]);
    return {a:lifts[0],b:lifts[1],c:lifts[2],lifts,events,Pawn,wait,until,opened,entities,round,reload};
}
{
    const {a,b,Pawn,opened,until,wait,events}=simulation();
    const one=new Pawn("LiftA"),two=new Pawn("LiftB");
    one.press();two.press();until(opened(a,0));until(opened(b,0));
    one.enter();two.enter();
    one.aim(6);two.aim(16);one.press();two.press();
    until(opened(a,6));assert.equal(b.mode,"moving");until(opened(b,16));
    assert.equal(two.rescues+one.rescues,0);
    wait(8);assert.equal(b.mode,"idle");
    two.angle={pitch:0,yaw:0};two.press();until(opened(b,16));
    two.aim(0);two.press();until(opened(b,0));
    assert.equal(b.car.speed,64);
    assert.equal(two.rescues,0);
    two.aim(6);two.press();until(opened(b,6));
    assert.equal(b.car.speed,126);
    assert.equal(two.rescues,0);
    console.log("PASS 17F to 1F at 64 units/s and next ascent to 7F at 126 units/s");
    for(const n of [16,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,0]){
        one.aim(n);one.press();until(opened(a,n));
        assert(Math.abs(one.pos.z/u-f[n]-.125)<.018);
    }
    assert.equal(one.rescues,0);
    assert(events.some(e=>e.tag==="LiftA"&&e.value==="1"));
    console.log("PASS A/B simultaneous service, reopening, normal rides without teleport");
}
{
    const {a,Pawn,opened,until,wait}=simulation();
    const caller=new Pawn("LiftA");
    for(let i=0;i<17;i++){caller.hall(i);caller.press();until(opened(a,i))}
    caller.pos.x=82.34*u;wait(9);assert.equal(a.mode,"open");
    caller.hall(16);until(()=>a.mode==="closing");wait(.3);
    caller.pos.x=82.38*u;until(opened(a,16));wait(8);assert.equal(a.mode,"open");
    console.log("PASS all 17 landing calls, anti-pinch during dwell and closure");
}
{
    const {a,b,Pawn,wait,until,opened,entities,round,reload}=simulation();
    const caller=new Pawn("LiftA"),other=new Pawn("LiftB");
    caller.press();until(opened(a,0));caller.enter();
    entities.LiftA_L01.lock=true;
    caller.aim(6);caller.press();wait(6);assert.equal(a.floor,0);
    assert.notEqual(a.mode,"moving");
    entities.LiftA_L01.lock=false;until(opened(a,6));
    caller.aim(16);caller.press();until(()=>a.mode==="moving");wait(1);
    entities.LiftA.lock=true;wait(3);assert.equal(caller.rescues,1);
    assert(a.doors.every(d=>d.every(e=>Math.abs(e.pos.y-e.base)<1e-5)));
    entities.LiftA.lock=false;until(()=>a.mode==="open"||a.mode==="idle");
    round();wait(.25);reload();wait(.25);other.press();until(opened(b,0));
    entities.LiftA_L12.ok=false;
    caller.hall(2);caller.press();wait(10);assert.equal(a.ready,false);
    entities.LiftA_L12.ok=true;wait(2);assert.equal(a.ready,true);
    console.log("PASS blocked leaf, stalled car rescue, round/reload and missing door lockout");
}

{
    const {a,b,c,Pawn,opened,until}=simulation();
    const riders=[a,b,c].map(l=>new Pawn(l.name));
    for(const p of riders)p.press();
    until(()=>[a,b,c].every(l=>opened(l,0)()));
    for(const [i,p] of riders.entries()){
        p.enter();p.aim([16,6,12][i]);p.press();
    }
    until(()=>[a,b,c].every(l=>l.mode==="moving"));
    until(opened(b,6));until(opened(c,12));until(opened(a,16));
    assert(riders.every(p=>p.rescues===0));
    console.log("PASS independent A/B/C simultaneous rides to 17F, 7F and 13F");
}
for (const [id,tag] of Object.keys(cy).entries()) {
    const {lifts,opened,until,wait,Pawn,events,entities}=simulation();
    const lift=lifts[id], p=new Pawn(tag);
    const top=floors[tag]-1;
    for(let n=0;n<=top;n++){
        p.hall(n);p.press();until(opened(lift,n));
        assert.equal(lift.floor,n);
        assert(Math.abs(lift.car.pos.z/u-.125-levels[tag][n])<.00001);
    }
    p.pos.x=(82.34+dx[tag])*u;wait(9);assert.equal(lift.mode,"open");
    p.hall(top);until(()=>lift.mode==="closing");wait(.3);
    p.pos.x=(82.38+dx[tag])*u;until(opened(lift,top));wait(8);assert.equal(lift.mode,"open");
    p.enter();
    // An empty panel cell must never address another car or an absent door.
    for (const n of [top+1,17]){
        p.aim(n);p.press();wait(.13);
        assert.equal(lift.queue.length,0);assert.equal(lift.mode,"open");
    }
    for(let n=0;n<=top;n++){
        p.aim(n);p.press();until(opened(lift,n));
        assert(Math.abs(p.pos.z/u-levels[tag][n]-.125)<.00001);
        assert.equal(lift.car.speed,n===0?64:126);
    }
    console.log("Exact landing datums (m)",tag,levels[tag].map(z=>z.toFixed(2)).join(" "));
    assert.equal(p.rescues,0);
    assert(events.some(e=>e.tag===tag&&e.value==="1"));
    assert(events.every(e=>e.tag.startsWith(tag)));
    p.aim(0);p.press();until(()=>lift.mode==="moving");wait(1);
    entities[tag].lock=true;wait(3);assert.equal(p.rescues,1);
    assert(Math.abs(p.pos.x/u-(84.55+dx[tag]))<.001);
    assert(Math.abs(p.pos.y/u-cy[tag])<.001);
    assert(Math.abs(p.pos.z/u-(levels[tag][top]+.07))<.001);
    assert(lift.doors.every(d=>d.every(e=>Math.abs(e.pos.y-e.base)<1e-5)));
    entities[tag].lock=false;until(()=>lift.mode==="open"||lift.mode==="idle");
    console.log("PASS",tag,floors[tag],"hall calls and cabin selections, blank cells, speeds, anti-pinch and local recovery");
}
{
    const {c,opened,until,wait,Pawn,reload,entities}=simulation();
    const p=new Pawn("LiftC",3);
    // Both intermediate landings of the open-air fork are offset from A/B.
    assert(Math.abs(levels.LiftA[4]-levels.LiftC[3]-1.93)<1e-8);
    assert(Math.abs(levels.LiftC[4]-levels.LiftA[4]-1.40)<1e-8);
    p.press();until(opened(c,3));p.enter();
    for(const n of [4,6,5,4,3]){
        p.aim(n);p.press();until(opened(c,n));
        assert(Math.abs(p.pos.z/u-.125-levels.LiftC[n])<.00001);
        reload();wait(.25);until(opened(c,n));assert.equal(c.floor,n);
    }
    p.aim(4);p.press();until(()=>c.mode==="moving");wait(.25);
    entities.LiftC.lock=true;wait(3);
    assert.equal(p.rescues,1);
    assert(Math.abs(p.pos.z/u-13.64)<.00001);
    entities.LiftC.lock=false;until(()=>c.mode==="idle"||c.mode==="open");
    console.log("PASS C custom 4/5/6/7F datums, descending returns, reloads and 4F recovery");
}

{
    const {a,Pawn,wait,until,opened}=simulation();
    const p=new Pawn('LiftA');
    p.ghost=true;
    p.press();wait(2);
    assert.equal(a.mode,'idle');assert.equal(a.queue.length,0);
    p.ghost=false;p.press();until(opened(a,0));
    p.enter();p.ghost=true;
    p.aim(4);p.press();wait(12);
    assert.equal(a.mode,'idle');assert.equal(a.floor,0);
    console.log('PASS free flight does not call, select or obstruct lift, normal use after landing.');
}
