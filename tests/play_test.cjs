const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm'),path=require('node:path');
const script=fs.readFileSync(path.join(__dirname,'../content/csgo_addons/ridge_heights_n/maps/scripts/ridge_walk.js'),'utf8');
// Optional second pass against a locally installed CS2 Workshop Tools SDK.
const apiPath=process.env.CS2_POINT_SCRIPT;
if (apiPath) {
    const dts=fs.readFileSync(apiPath,'utf8');
    for(const [,m] of script.matchAll(/\.(\w+)\(/g)) if(/^[A-Z]/.test(m))
        assert.ok(dts.includes(m+'(')||dts.includes(m+'<'),m);
}
if (process.env.RIDGE_COMPILED_WALK) {
    const bin=fs.readFileSync(process.env.RIDGE_COMPILED_WALK);
    assert(bin.includes(Buffer.from(script)),'compiled walk script is stale');
}
assert.ok(!/sv_cheats|ClientCommand|RegisterCheatCommand|\bbind\b/.test(script));
const CSWeaponType={KNIFE:0,GRENADE:9,UNKNOWN:12},CSInputs={WALK:16,RELOAD:1024,ATTACK:256,ATTACK2:512},CSGearSlot={RIFLE:0,PISTOL:1,KNIFE:2,GRENADES:3,C4:4,BOOSTS:5},CSMoveType={WALK:1,NOCLIP:4}
const CSLoadoutSlot={MELEE:1};let profileName='weapon_knife_t',askedKnife=[];
const CSGrenadeType={SMOKE:5,HE:0,FLASHBANG:1,MOLOTOV:2,INCENDIARY:3,DECOY:4}
let hud={},fx=[],gifts=[],full=false,unavailable=false,animFallback=false;
const panel={IsValid:()=>true,SetDialogVariableStringForPlayer:(slot,id,key,str)=>{assert.equal(slot,0);assert.equal(id,'Item');hud[key]=str}, SetHasClassForPlayer:(slot,id,key,on)=>{assert.equal(slot,0);assert.equal(id,'Notice');hud[key]=on}}

let auto=0,team=0,warmup=true
const GameRules={IsWarmupPeriod:()=>warmup,EndWarmup:()=>{warmup=false},IsTeamIntroPeriod:()=>!!cvars.mp_team_intro_time,IsFreezePeriod:()=>!!cvars.mp_freezetime}
const visual=(name)=>{const e={name,states:[],positions:[],active:false,IsValid:()=>true,FireInput:({input})=>{
  if(['Start','Enable'].includes(input)) e.active=true; else if(['Stop','Disable'].includes(input))e.active=false;else throw Error('unknown signal')
  e.states.push(input);fx.push([name,input])},Teleport:b=>{e.positions.push(b)},Move:b=>{e.positions.push(b)}}
  return e
}
const model=visual('token'),steam=visual('mist'),left=visual('puff0'),right=visual('puff1')
const cached={ridge_echo_hud:panel,ridge_mist_token:model,ridge_wisp:steam,ridge_puff_0:left,ridge_puff_1:right}
const Entities={FindByName:n=>cached[n]?[cached[n]]:[]}
const allOff=()=>[model,steam,left,right].every(w=>!w.active)
const actions=[],commands=[],post=[],cb={},cvars={},log=[],blocked=new Set()
let trace=(q)=> {
  const at=q.start
  assert.equal(q.isDucked,false);
  assert.equal(q.player,p);
  const stuck=at.z<0 || (at.x>=120&&at.x<=145&&at.z<900);
  const hit=!stuck && at.x<500 && q.end && q.end.z<=0
  return {startedInSolid:stuck,didHit:!!hit||stuck,normal:{z:1},end:hit?{...at,z:0}:at}
}
let t=0,key=0,menu=false,budget=800,active,inv=new Map(),armor=0,helmet=false,shots=0
const Console={Log:s=>log.push(s),GetConvarString:k=>cvars[k]==null?undefined:String(cvars[k]),SetConvar:(k,v)=>{if(!blocked.has(k))cvars[k]=v},ServerCommand:str=>{commands.push(str);let [k,v]=str.split(' ');if(v)cvars[k]=v}}
const Instance={TraceLine:({start,end})=>({didHit:end.z<0,end:{...end,z:0}}),GetGameTime:()=>t,GetAllPlayerControllers:()=>[c],QueueAfterThinks:f=>post.push(f),SetNextThink:when=>assert.equal(when,t),TracePlayer:config=>trace(config),OnScriptReload:({after})=>cb.reload=after}
for(const k of ['OnActivate','OnPlayerActivate','OnPlayerDisconnect','OnWeaponPickup','OnWeaponDrop','OnRoundStart','OnPlayerReset','OnModifyPlayerDamage','OnGunFire','OnGrenadeThrow','OnGrenadeBounce','SetThink']) Instance[k]=f=>cb[k]=f
const c={IsBot:()=>false,IsValid:()=>true,JoinTeam:n=>{auto++;team=n},GetTeamNumber:()=>team,GetPlayerSlot:()=>0,GetWeaponDataForLoadoutSlot:(slot,side)=>{assert.equal(slot,1);assert([2,3].includes(side));return profileName&&{GetName:()=>profileName,GetType:()=>0,GetGearSlot:()=>2}},GetMoneySpendableNow:()=>budget,AddMoneySpendableNow:amt=>{budget+=amt},GetPlayerPawn:()=>p}
const p={GetEyeAngles:()=>({yaw:10,pitch:0}),GetEyePosition:()=>({x:0,y:0,z:65}),IsValid:()=>true,IsAlive:()=>true,GetTeamNumber:()=>2,IsBuyMenuOpen:()=>menu,
  xyz:{x:0,y:0,z:2},kind:1,GetMoveType(){return this.kind},SetMoveType(k){this.kind=k},
  GetAbsOrigin(){return this.xyz},Teleport({position,velocity}){assert.equal(Math.hypot(velocity.x,velocity.y,velocity.z),0);if(position)this.xyz=position},
  IsInputPressed:mask=>!!(mask&key),WasInputJustPressed:mask=>!!(mask&key),GetArmor:()=>armor,HasHelmet:()=>helmet,
  DestroyWeapons(){throw Error("must not clear the loadout")},
  DestroyWeapon(w){assert(w.alive);w.Remove()},GiveNamedItem(name,select){if(name.match(/grenade|flashbang|molotov|decoy/)){const prev=active;if(full)return;gifts.push(name);let w=p.FindWeapon(name);if(!w){w=give(name,3,0);w.reserve=1}else w.reserve++;if(!select)active=prev;return}if(name.startsWith('weapon_knife')){askedKnife.push(name);give(name,2,0)}else{assert.equal(name,'weapon_healthshot');give(name,5,0)}},
  FindWeapon:name=>[...inv.values()].find(w=>w.name===name),FindWeaponBySlot:slot=>inv.get(slot),GetActiveWeapon:()=>active,
  SwitchToWeapon(w){assert(w?.alive);active=w}
}
function give(name,slot,price,broken=false){
  if(budget<price)return null
  if(inv.has(slot)){const old=inv.get(slot);old.owner=undefined;cb.OnWeaponDrop({weapon:old})}
  budget-=price
  const w={name,slot,alive:true,owner:p,clip:1,reserve:2,IsValid:()=>w.alive,GetOwner:()=>w.owner,GetData:()=>({GetName:()=>name,GetGearSlot:()=>slot,GetType:()=>name.includes("knife")?0:slot===3?9:12}),
    Remove(){w.alive=false;if(inv.get(slot)===w)inv.delete(slot);if(w===active)active=undefined},
    GetClipAmmo:()=>w.clip,GetReserveAmmo:()=>w.reserve,SetClipAmmo:n=>{if(!broken)w.clip=n},SetReserveAmmo:n=>w.reserve=n}
  inv.set(slot,w);active=w;cb.OnWeaponPickup({weapon:w});
  return w
}
function tick(dt=.36,input=0){t+=dt;key=input;cb.SetThink();while(post.length)post.shift()();key=0;assert(!log.some(s=>s.includes("fallback")),log.join('\n'))}
vm.runInNewContext(script.replace(/^import .*;$/m,''),{Console,Instance,GameRules,CSGrenadeType,Entities,CSWeaponType,CSMoveType,CSGearSlot,CSLoadoutSlot,CSInputs})
blocked.add('mp_buytime');cb.OnActivate();cb.OnPlayerActivate({player:c});assert.equal(team,2);cb.OnPlayerActivate({player:c});
assert.equal(auto,1);assert.equal(warmup,false);assert.equal(cvars.mp_team_intro_time,0);assert.equal(cvars.mp_freezetime,0);
cb.OnPlayerActivate({player:{...c,IsBot:()=>true,GetPlayerSlot:()=>3}});assert.equal(auto,1);
console.log("PASS joins only local human on T once, no warmup, team intro or freeze timer");
const originalEquipped=give("weapon_knife_t",2,0);
originalEquipped.finish={custom:true};cb.OnRoundStart();cb.OnPlayerReset({player:p});tick();tick(1);
assert.equal(askedKnife.length,0);assert.equal(originalEquipped,inv.get(2));assert(originalEquipped.finish.custom);
assert.equal(budget,16000);assert.equal(cvars.mp_buy_anywhere,1);assert.equal(Number(cvars.mp_buytime),9999);assert.equal(cvars.mp_buy_allow_grenades,true)
assert(commands.includes('bot_kick'));assert(cb.OnModifyPlayerDamage().abort);assert.equal(inv.size,1);assert.equal(inv.get(2).slot,2)
console.log('PASS local API, compiled source, no keybinds or global cheats, native menu rules, budget once, no damage')
const R=CSInputs.RELOAD,F=R|CSInputs.WALK
menu=true;tick(.4,F);assert.equal(p.kind,1);assert.equal(inv.size,1);assert.equal(inv.get(2).slot,2)
const side=give('weapon_side',1,500);assert.equal(side.clip+side.reserve,0);tick()
const main=give('primary',0,2100);tick();assert.equal(main.clip+main.reserve,0)
armor=100;helmet=true;budget-=1000;tick();menu=false;tick()
assert.equal(budget,12400);tick(31);assert.equal(budget,12400)
main.clip=3;side.reserve=12;tick();assert.equal(main.clip+side.reserve,0);
tick(.5,R);assert.equal(active.slot,5);tick(.02,R);assert.equal(active.slot,5)
tick(.5,R);assert.equal(active,main);assert.equal(inv.size,3);assert.equal(budget,12400)
p.SwitchToWeapon(side);tick(.4,R);tick(.4,R);assert.equal(active,side)
const fresh=give('new',1,400);tick();assert(!side.alive);assert.equal(inv.get(1),fresh);assert.equal(inv.get(0),main)
assert.equal(give('too_expensive',1,16000),null);tick();assert.equal(active,fresh)
console.log('PASS native budget deltas, purchases, replacement, active and stowed items, R medical and return, B menu blocks flight and R')
tick(.5,F);assert.equal(p.kind,4);p.xyz={x:20,y:0,z:600};tick(.1,F);assert.equal(p.kind,4);tick(.3);tick(.36,F)
assert.equal(p.kind,1);assert.equal(p.xyz.z,1);assert.equal(p.xyz.x,20)
assert.equal(active,fresh);assert.equal(inv.get(0),main)
tick(.4,F);p.xyz={x:130,y:0,z:100};tick(.4,F);assert.equal(p.kind,1);assert(p.xyz.x<120||p.xyz.x>145)
tick(.4,F);const start=p.xyz;p.xyz={x:1000,y:0,z:3000};tick(.4,F);assert.equal(p.xyz.x,start.x);assert.equal(p.kind,1)
tick(.4,F);p.xyz={x:1000,y:0,z:3000};const original=trace;trace=()=>({startedInSolid:true,didHit:true});tick(.4,F);trace=original;assert.equal(p.xyz.x,157.4804);assert.equal(p.kind,1)
console.log("PASS takeoff, debounce, ordinary descent, wall, void, last fallback and inventory persistence")
assert.equal(inv.get(2).name,'weapon_knife_t')
const kinds=['hegrenade','flashbang','molotov','incgrenade','decoy','smokegrenade']
function buy(kind){
    menu=true;const tool=give('weapon_'+kind,3,50);tool.reserve=1;tick(.1);menu=false;tick(.3);return tool
}
function release(w,kind,{spare=false,stale=false,repeat=false,ghost=false}={}){
    const shot={IsValid:()=>!shot.removed,GetThrower:()=>p,GetGrenadeType:()=>kinds.indexOf(kind),Remove:()=>shot.removed=true}
    if(stale)w.Remove()
    const event={weapon:w,projectile:shot}
    cb.OnGrenadeThrow(event)
    if(repeat)cb.OnGrenadeThrow(event)
    assert.equal(!!shot.removed,false);if(!spare)w.Remove();else --w.reserve
    active=inv.get(2)
}
for(const prop of kinds){
    const tool=buy(prop),before=budget,n=gifts.length,k=fx.length
    tick(.2,256);tick(.2,512);assert.equal(active,tool);assert.equal(inv.get(3),tool)
    release(tool,prop,{stale:prop==='hegrenade',repeat:true})
    assert.equal(hud.Visible,true);assert.equal(hud.Ready,false);assert(hud.prop)
    assert.equal(fx.length,k)
    tick(.18);assert.equal(gifts.length,n);
    if(prop==='smokegrenade'){tick(.49);assert.equal(gifts.length,n);tick(.33)}else tick(.42)
    assert.equal(gifts.length,n+1);assert.equal(gifts[n],tool.name)
    assert.equal(budget,before);assert.equal(active.name,tool.name)
    assert.equal(hud.Ready,true);assert.equal(hud.Visible,true)
    assert.equal(inv.get(0),main);assert.equal(inv.get(1),fresh);
    tick(2);assert.equal(hud.Visible,false)
    tick(1.1);assert(allOff());
    tick(3.4);assert(allOff())
}
console.log("PASS six purchased prop types including stale item and duplicate event, no payment on recovery, matching item, feedback shown + dismissed, all six keep native effects")
let w=buy('flashbang');w.reserve=2;tick(.3);release(w,'flashbang',{spare:true})
tick(.6);assert.equal(inv.get(3).reserve,2);assert.equal(active,w);assert(hud.Ready)
w=buy('decoy');const n=gifts.length;release(w,'decoy');p.SwitchToWeapon(main);tick(.6);assert.equal(active,main);assert.equal(inv.get(3).name,'weapon_decoy');assert.equal(gifts.length,n+1)
w=buy('smokegrenade');release(w,'smokegrenade');menu=true;tick(.8);assert.equal(gifts.length,n+1)
full=true;menu=false;tick(.5);tick(.7);assert(hud.Deferred);assert(!hud.Ready)
full=false;tick(.75);assert.equal(gifts.length,n+2);assert.equal(inv.get(3).name,'weapon_smokegrenade')
assert.equal(active.slot,2);assert(hud.Ready)
w=inv.get(3);release(w,'smokegrenade');assert(allOff());tick(.7);assert(allOff())
tick(.4);assert.equal(active.name,'weapon_smokegrenade');tick(3);assert(allOff());tick(3.2);assert(allOff())
console.log('PASS stacked items, no forced switch, menu suspension, wait for capacity, reissue, independent smoke lifetime')
w=buy('smokegrenade');release(w,'smokegrenade');const receipts=gifts.length
cb.OnPlayerReset({player:p});tick();tick(4);assert.equal(gifts.length,receipts);assert(allOff());assert(!hud.Visible);assert.equal(active.slot,2)
assert(!log.some(s=>/service:|[Ff]allback|[Uu]navailable|unexpected/.test(s)),log.join('\n'))
console.log('PASS round cleanup, no phantom return on respawn, no visual state leaks')
for(const slot of [3,4,6]){const w=give('blocked',slot,0);tick();assert(!w.alive)}
let faulty=give('bad',0,0,true);tick();assert(!faulty.alive)
tick(.35,F);assert.equal(p.kind,4);cb.OnPlayerReset({player:p});cb.OnRoundStart();tick();assert.equal(p.kind,1);assert.equal(inv.size,1);assert.equal(inv.get(2).slot,2);assert.equal(budget,16000)
tick(.5,R);assert.equal(active.slot,5);tick(.5,R);assert.equal(inv.size,1);assert.equal(inv.get(2).slot,2)
cvars.mp_buytime=0;cb.reload();tick();assert.equal(Number(cvars.mp_buytime),9999)
assert.equal(log.filter(x=>x.includes("Unexpected")).length,0)
console.log("PASS disallowed items, zero-ammo fail-closed, respawn and script reload; all simulated checks complete")



for (const fps of [30,60,64,120,144]) {
    let kit=buy("smokegrenade");
    const balance=budget, prev=gifts.length;
    for (let j=0;j<5;j++){
        release(kit,"smokegrenade",{repeat:true})
        for(let z=0;z<fps*2;z++){
            tick(1/fps);
            assert(allOff());
        }
        kit=inv.get(3)
        assert.equal(kit.name,"weapon_smokegrenade")
        assert.equal(budget,balance)
        assert.equal(gifts.length,prev+j+1)
    }
    tick(7.5);assert(allOff())
}
console.log("PASS 25 repeated releases at 30/60/64/120/144 Hz with a duplicate event on each. One grant each, inventory intact, no residual effects.")
assert(!script.includes(".DestroyWeapons("))
assert.equal(originalEquipped,inv.get(2))
assert.equal(askedKnife.length,0)
assert(originalEquipped.finish.custom)
assert(log.some(v=>v.includes("source=CS2 spawn")))
console.log("PASS engine-issued melee identity, including finish metadata, survives respawns, swaps, reloading, medical, flight and all simulated utility releases")
// Delay native equipment, then provide a distinctive instance. A class-name reissue must never replace it.
cb.OnPlayerReset({player:p});originalEquipped.Remove();profileName='weapon_knife_equipped';tick(.05);tick(.1)
assert(!inv.has(2));assert.equal(askedKnife.length,0)
const nativeBlade=give(profileName,2,0);nativeBlade.finish={testPattern:81};tick(.35);tick(3.4)
assert.equal(nativeBlade,inv.get(2));assert.equal(askedKnife.length,0)
cb.reload();tick(.1);assert.equal(nativeBlade,inv.get(2));assert.equal(nativeBlade.finish.testPattern,81)
console.log("PASS delayed engine loadout is preserved; reload never falls back to the side default when an equipped item exists")
cb.OnPlayerReset({player:p});nativeBlade.Remove();tick(.05);tick(.35);assert(!inv.has(2))
tick(.15);tick(.12);assert.equal(askedKnife.length,1);assert.equal(askedKnife[0],profileName)
const recovered=inv.get(2);assert.equal(recovered.name,profileName);tick(5);assert.equal(askedKnife.length,1)
console.log("PASS only an empty slot after the grace period requests the melee class from the actual loadout, once")

function probeItem(kind) {
    const item={IsValid:()=>!item.removed,GetThrower:()=>p,GetGrenadeType:()=>kind,
        GetAbsOrigin:()=>item.xyz,xyz:{x:0,y:0,z:0},removed:false,mutations:0,Remove(){this.removed=true},
        Teleport(){this.mutations++},Move(){this.mutations++},Detonate(){this.mutations++},FireInput(){this.mutations++}}
    return item;
}
function throwObserved(weapon,item,dup=true){
    cb.OnGrenadeThrow({weapon,projectile:item})
    if(dup)cb.OnGrenadeThrow({weapon,projectile:item})
    weapon.Remove();active=inv.get(2)
}
for(const fps of [30,60,64,120,144]){
    const kit=buy('smokegrenade'),balance=budget,n=gifts.length
    const item=probeItem(5);throwObserved(kit,item)
    for(let i=0;i<fps*6;i++){
        item.xyz={x:i*225/fps,y:i/fps,z:2};tick(1/fps)
        assert(!item.removed);assert.equal(item.mutations,0)
    }
    assert.equal(gifts.length,n+1);assert.equal(budget,balance);assert.equal(hud.Visible,false)
    assert.equal(inv.get(2),recovered);assert.equal(active.name,'weapon_smokegrenade')
}
assert.equal(cb.OnModifyPlayerDamage({damage:125,damageTypes:1}).abort,true)
assert(!script.includes(".Detonate(")&&!script.includes("previewAt(")&&!script.includes("puff("))
assert(!script.includes("SpawnGrenadeProjectile")&&!script.includes("TraceLine("))
assert(script.split("\n").filter(x=>x.includes(".Teleport(")).every(x=>x.trim().startsWith("p.Teleport(")))
console.log("PASS native smoke remains untouched beyond the old distance, through recovery and later ticks at 5 update rates, zero teleports, lifetime edits or duplicate particle starts")
for(let id=0;id<6;id++){
    for(const fps of [30,60,64,120,144]){
        const kit=buy(kinds[id]),item=probeItem(id)
        const before=budget,prior=gifts.length;
        throwObserved(kit,item,true)
        cb.OnGrenadeBounce({projectile:item})
        cb.OnGrenadeBounce({projectile:item})
        for(let i=0;i<fps*3;i++){
            tick(1/fps);
            assert(!item.removed && item.mutations===0)
        }
        assert.equal(before,budget);assert.equal(gifts.length,prior+1)
        assert.equal(active.name,'weapon_'+kinds[id])
        assert.equal(hud.Visible,false)
        assert.equal(cb.OnModifyPlayerDamage({damage:100,damageTypes:id+1,inflictor:item}).abort,true)
        assert.equal(inv.get(2),recovered)
    }
}
assert.equal(log.filter(line=>line.includes("Native contact observed")).length,30)
console.log("PASS all six utilities at five frame rates, no forced distance or early effect, two contacts, one free inventory return, no damage")
const sideSpecific=buy("incgrenade"),sharedEffect=probeItem(2),sideCash=budget;
throwObserved(sideSpecific,sharedEffect);tick(1.3)
assert(!sharedEffect.removed);assert.equal(active.name,"weapon_incgrenade");assert.equal(budget,sideCash)
console.log("PASS shared fire-effect classes still return the correct side's purchased item")
const resetSmoke=probeItem(5);throwObserved(buy("smokegrenade"),resetSmoke);tick(.1);cb.OnPlayerReset({player:p});tick(2);
assert(!resetSmoke.removed&&resetSmoke.mutations===0);assert.equal(recovered,inv.get(2));assert(allOff())
const broken=probeItem(5);broken.GetGrenadeType=()=>{throw Error("no type")};
throwObserved(buy("smokegrenade"),broken,false);tick(1)
assert(broken.removed);assert.equal(active.name,'weapon_smokegrenade');assert(allOff())
console.log("PASS unknown effect is discarded, recovery remains available and native smoke survives reset")
// Reproduce the late GC update observed on this install. Selection, money and inventory are independent.
cb.OnPlayerReset({player:p});recovered.Remove();profileName="weapon_knife_t";
const first=give(profileName,2,0);tick(.1);tick(4);assert.equal(inv.get(2),first)
const itemInHand=buy('smokegrenade');const beforeSync=budget,beforeReq=askedKnife.length;
profileName="weapon_knife_example";tick(.16);assert.equal(first,inv.get(2));menu=true;tick(.4);
assert.equal(first,inv.get(2));menu=false;tick(.25);tick(.2)
const synced=inv.get(2);assert.equal(synced.name,profileName);assert(!first.alive);
assert.equal(active,itemInHand);assert.equal(budget,beforeSync);assert.equal(askedKnife.length,beforeReq+1)
for(let i=0;i<35;i++)tick(.5);
assert.equal(inv.get(2),synced);assert.equal(askedKnife.length,beforeReq+1)
profileName='weapon_knife_t';tick(3);assert.equal(inv.get(2),synced);
console.log("PASS late equipped melee data replaces the transient default once, waits for the menu, preserves the selected item and money, and never replaces a customized knife")
assert.equal(fx.length,0)
console.log("PASS legacy display model and all legacy environmental particles stay off")
