// Ridge Heights 0.8N. Local, single-player gallery only.
// Native buy UI handles pricing, available loadout, swaps and transaction rules.
// No live ammunition or damage. The six buy-menu utilities keep their own CS2 effects. Do not remap any keys.
import { Instance, Entities, CSGrenadeType, Console, GameRules, CSInputs, CSGearSlot, CSLoadoutSlot, CSWeaponType, CSMoveType } from "cs_script/point_script";

const WALLET = 16000;
const PRIMARY = CSGearSlot.RIFLE, SECONDARY = CSGearSlot.PISTOL, MED = CSGearSlot.BOOSTS;
const KIT = CSGearSlot.GRENADES, KNIFE = CSGearSlot.KNIFE;
const display = new Set(["flashbang","smokegrenade","decoy","hegrenade","molotov","incgrenade"]);
const propName = "weapon_healthshot";
const people = new Map();
const ok = x => !!x && x.IsValid();
const log = text => Console.Log("[Showroom N] " + text);
const nameOf = w => w.GetData().GetName().replace(/^weapon_/, "");
const slotOf = w => w.GetData().GetGearSlot();
const regular = slot => slot === PRIMARY || slot === SECONDARY;
const heldSlots = [PRIMARY, SECONDARY, MED, CSGearSlot.KNIFE, CSGearSlot.GRENADES, CSGearSlot.C4];

// Session rules, never written to user config. Re-check when game mode defaults apply.
const rules = [
    ["mp_ignore_round_win_conditions", true], ["bot_quota", 0],
    ["mp_timelimit", 0], ["mp_warmup_offline_enabled", false], ["mp_warmuptime",0],
    ["mp_team_intro_time", 0], ["mp_freezetime", 0], ["mp_free_armor", 0],
    ["mp_buy_allow_grenades", true], ["mp_items_prohibited","31,49"],
    ["mp_maxmoney", WALLET], ["mp_startmoney", WALLET],
    ["mp_buy_anywhere", 1], ["mp_buytime", 9999]
];
function matches(value, goal) {
    if (value === undefined) return false;
    if (typeof goal === "boolean") return String(value).toLowerCase() === String(goal) || Number(value) === +goal;
    if (typeof goal === "number") return Number(value) === goal;
    return String(value) === goal;
}
function getSetting(key) {
    try {return Console.GetConvarString(key);} catch(e) {return undefined;}
}
function ensureRules() {
    for(const [key,value] of rules) {
        if(matches(getSetting(key),value)) continue;
        try {Console.SetConvar(key,value);} catch(e) {}
        if(!matches(getSetting(key),value)) {
            try {Console.ServerCommand(key+" "+(typeof value==="boolean" ? +value : value));}
            catch(e) {log("Setting unavailable: "+key);}
        }
    }
}

// In this local gallery, enter the T side once on first load. Do not undo a later user team change.
const joined=new Set();
let entryAt=-1,entryReported=false;
Instance.OnPlayerActivate(({player})=>{
    if(!ok(player)||player.IsBot()) return;
    const slot=player.GetPlayerSlot();
    if(joined.has(slot)) return;
    joined.add(slot);
    entryAt=Instance.GetGameTime();
    entryReported=false;
    ensureRules();
    if(GameRules.IsWarmupPeriod()) GameRules.EndWarmup();
    if(player.GetTeamNumber()!==2) player.JoinTeam(2);
    log("Auto-join T requested.");
});
Instance.OnPlayerDisconnect(({playerSlot})=>joined.delete(playerSlot));
function verifyEntry(p,t) {
    if(entryReported||entryAt<0) return;
    if(!GameRules.IsWarmupPeriod() && !GameRules.IsTeamIntroPeriod() && !GameRules.IsFreezePeriod()) {
        log("Play enabled, team="+p.GetTeamNumber()+", post-activation delay="+Math.max(0,t-entryAt).toFixed(3)+"s.");
        entryReported=true;
    }
}

let reportAt = 0, checkAt = 0;
function setup() {
    clearAll();
    ensureRules();
    Console.ServerCommand("bot_kick");
    if(GameRules.IsWarmupPeriod()) GameRules.EndWarmup();
    checkAt = Instance.GetGameTime() + 1;
    reportAt = checkAt + .25;
    Instance.SetNextThink(Instance.GetGameTime());
}
function permitted(w) {
    if(!ok(w)) return false;
    const slot = slotOf(w);
    if(slot===KIT) return display.has(nameOf(w)) && w.GetData().GetType()===CSWeaponType.GRENADE;
    if(slot===KNIFE) return true;
    if(!regular(slot)) return slot === MED && nameOf(w) === "healthshot";
    if(w.GetClipAmmo() !== 0) w.SetClipAmmo(0);
    if(w.GetReserveAmmo() !== 0) w.SetReserveAmmo(0);
    return w.GetClipAmmo() === 0 && w.GetReserveAmmo() === 0;
}
function removeOne(w,p) {
    if(!ok(w)) return;
    if(ok(p) && w===p.FindWeaponBySlot(KNIFE)) return;
    if(ok(p) && w.GetOwner() === p) p.DestroyWeapon(w);
    else w.Remove();
}
function checkItem(w,p) {
    if(!ok(w)) return false;
    try {if(permitted(w)) return true;}
    catch(e) {log("Item check failed: "+e);}
    removeOne(w,p);
    return false;
}
// Visual and audio feedback stays native. Nothing in this single-player gallery
// should remove health, including a player's own utility.
let damageGuardReported=false;
Instance.OnModifyPlayerDamage(() => {
    if(!damageGuardReported) {
        damageGuardReported=true;
        log("Damage ignored in walk mode.");
    }
    return {abort:true};
});

// Compact Panorama receipt for the local player.
const itemLabels={
    smokegrenade:["烟雾弹"],
    flashbang:["闪光弹"],
    hegrenade:["高爆手雷"],
    molotov:["燃烧瓶"],
    incgrenade:["燃烧弹"],
    decoy:["诱饵弹"]
};
let panel,attemptHud=0;
function getPanel(t) {
    if(ok(panel)) return panel;
    if(t<attemptHud) return;
    attemptHud=t+3;
    try {
        panel=Entities.FindByName("ridge_echo_hud")[0];
        log("Baked feedback panel ready="+ok(panel)+".");
    }catch(e){log("Panel unavailable: "+e);}
    return panel;
}
function receipt(s,tag,phase,t) {
    s.receiptUntil=t+(phase==="Ready"?1.65:1.25);
    try {
        const hud=getPanel(t);
        if(!ok(hud)) return;
        hud.SetDialogVariableStringForPlayer(s.slot,"Item","prop",itemLabels[tag][0]);
        hud.SetHasClassForPlayer(s.slot,"Notice","Ready",phase==="Ready");
        hud.SetHasClassForPlayer(s.slot,"Notice","Deferred",phase==="Deferred");
        hud.SetHasClassForPlayer(s.slot,"Notice","Visible",true);
    }catch(e){log("Panel display unavailable: "+e);}
}
function hide(s) {
    if(!s) return;
    s.receiptUntil=0;
    try {if(ok(panel)) panel.SetHasClassForPlayer(s.slot,"Notice","Visible",false);}catch(e){}
}


// The old preview emitters stay disabled. Keep the receipt independent
// from the effects, whose motion and lifetime are entirely under CS2 control.
function cleanup(s) {
    if(!s) return;
    hide(s);
    if(s.pending) s.pending.clear();
}
function clearAll() {
    for(const s of people.values()) cleanup(s);
    people.clear(); attemptHud=0;
}
function updateReceipt(s,t) {
    if(s.receiptUntil && t>=s.receiptUntil) hide(s);
}
// Only a confirmed release may create a return request. No universal refill loop.
const kindNames=new Map([
    [CSGrenadeType.SMOKE,"smokegrenade"], [CSGrenadeType.FLASHBANG,"flashbang"],
    [CSGrenadeType.HE,"hegrenade"], [CSGrenadeType.DECOY,"decoy"],
    [CSGrenadeType.MOLOTOV,"molotov"], [CSGrenadeType.INCENDIARY,"incgrenade"]
]);
function kitFor(p,tag) {
    for(const w of [p.FindWeapon("weapon_"+tag),p.FindWeapon(tag),p.FindWeaponBySlot(KIT),p.GetActiveWeapon()]) {
        if(ok(w) && slotOf(w)===KIT && nameOf(w)===tag) return w;
    }
}
function sizeOf(w){
    if(!ok(w)) return 0;
    try {return Math.max(1,Math.min(2,Number(w.GetReserveAmmo())||1));}catch(e){return 1;}
}
// The engine owns recognized utility instances. The map owns only the
// receipt and the later inventory grant. Never change the projectile on return.
const seenReleases=new WeakSet();
const firstBounce=new WeakSet();
Instance.OnGrenadeBounce(({projectile})=>{
    if(!ok(projectile) || !seenReleases.has(projectile) || firstBounce.has(projectile)) return;
    firstBounce.add(projectile);
    log("Native contact observed for "+kindNames.get(projectile.GetGrenadeType())+".");
});
function onDisplayReleased({weapon,projectile}){
    let p,tag;
    if(ok(projectile)){
        if(seenReleases.has(projectile)) return;
        try {p=projectile.GetThrower();}catch(e){}
        try {tag=kindNames.get(projectile.GetGrenadeType());}catch(e){}
        // Unknown objects never inherit scene effects from a stale HUD name.
        if(!display.has(tag)) projectile.Remove();
        else seenReleases.add(projectile);
    }
    const engineEffect=display.has(tag);
    try {
        if(ok(weapon)){
            if(!ok(p)) p=weapon.GetOwner() || weapon.GetOriginalOwner();
            const n=nameOf(weapon);
            // The two teams can share a fire effect. Return the purchased item.
            if(display.has(n) && (!tag || ((tag==="molotov" || tag==="incgrenade") &&
                                          (n==="molotov" || n==="incgrenade")))) tag=n;
        }
    } catch(e) {log("Release used cached display data.");}
    if(!ok(p) && people.size===1) p=people.keys().next().value;
    const s=people.get(p);
    if(!ok(p) || !s || !s.pending || !p.IsAlive()) return;
    const t=Instance.GetGameTime();
    if(!display.has(tag) && t-s.lastKitAt<1.2) tag=s.lastKit;
    if(!display.has(tag)) {log("Discarded unknown release.");return;}
    const existing=s.pending.get(tag);
    if(existing && t-existing.at<.25) return;
    const count=tag==="flashbang" && s.lastKit===tag && t-s.lastKitAt<1.2 ? s.lastSize : 1;
    const r={tag,at:t,due:t+(tag==="smokegrenade" ? .9 : .55),tries:0,expected:Math.max(existing?.expected||1,count),
        old:weapon,noSelect:false,ack:undefined};
    s.pending.set(tag,r);
    receipt(s,tag,"Pending",t);
    log("Release recorded for "+tag+". Native="+engineEffect+".");
}
Instance.OnGrenadeThrow(onDisplayReleased);
function complete(p,s,r,w,t) {
    s.pending.delete(r.tag);
    receipt(s,r.tag,"Ready",t);
    const active=p.GetActiveWeapon();
    const click=CSInputs.ATTACK|CSInputs.ATTACK2;
    if(!s.menu && !r.noSelect && !p.IsInputPressed(click) && ok(w) &&
       (!ok(active) || slotOf(active)===KNIFE || active===r.old)) {
        try {p.SwitchToWeapon(w);} catch(e){}
    }
    log("Return confirmed for "+r.tag+", grants="+r.tries+".");
}
function serviceReturns(p,s,t,open,current) {
    if(!s.pending || !s.pending.size) return;
    for(const r of s.pending.values()) {
        if(open || (ok(current) && current!==r.old && slotOf(current)!==KNIFE)) r.noSelect=true;
        if(t<r.due) continue;
        // Always check by item name because several different props share slot 4.
        const w=kitFor(p,r.tag) || (ok(r.ack) && r.ack.GetOwner()===p ? r.ack : undefined);
        if(w && sizeOf(w)>=r.expected){
            if(w===r.old && !r.tries && t-r.at<.95) {r.due=t+.1;continue;}
            complete(p,s,r,w,t); continue;
        }
        // A user-selected item or a full inventory must never be displaced.
        if(open) {r.due=t+.15;continue;}
        if(r.tries && ok(r.ack) && r.ack.GetOwner()===p) {
            complete(p,s,r,r.ack,t); continue;
        }
        if(r.tries>0 && !r.deferShown) {
            receipt(s,r.tag,"Deferred",t);r.deferShown=true;
            log("Waiting for a free slot: "+r.tag+".");
        }
        // A new purchase may have filled the slot in the interim. Wait for space.
        r.tries++;
        r.due=t+(r.tries<3 ? .55 : 2);
        try {
            p.GiveNamedItem("weapon_"+r.tag,false);
            const fresh=kitFor(p,r.tag);
            if(fresh && sizeOf(fresh)>=r.expected) complete(p,s,r,fresh,t);
        }catch(e) {log("Return deferred: "+e);}
    }
}
Instance.OnGunFire(({weapon}) => {
    if(ok(weapon) && regular(slotOf(weapon))) {
        removeOne(weapon,weapon.GetOwner());
        log("Unexpected discharge. Display withdrawn.");
    }
});
Instance.OnWeaponPickup(({weapon}) => {
    if(!ok(weapon)) return;
    // Clear at acquisition and after the engine has completed the transaction.
    try {permitted(weapon);} catch(e) {}
    Instance.QueueAfterThinks(() => {
        if(!ok(weapon)) return;
        const p=weapon.GetOwner();
        if(checkItem(weapon,p) && ok(p) && people.has(p)) {
            const slot=slotOf(weapon);
            if(regular(slot)) log("Held "+nameOf(weapon)+" (0 / 0).");
            if(slot===KIT) {
                const s=people.get(p),tag=nameOf(weapon);
                const pending=s.pending?.get(tag);
                if(pending && pending.tries>0 && weapon!==pending.old) pending.ack=weapon;
                log("Utility display ready: "+tag+".");
            }
            if(slot===KNIFE) log("Knife model ready.");
        }
    });
});
Instance.OnWeaponDrop(({weapon}) => {
    Instance.QueueAfterThinks(() => {
        if(ok(weapon) && !ok(weapon.GetOwner())) weapon.Remove();
    });
});
Instance.OnPlayerReset(({player}) => {
    cleanup(people.get(player));
    people.delete(player);
    // Let the game finish assigning the player's equipped melee on reset.
});
Instance.OnRoundStart(() => {
    clearAll();
    ensureRules();
    checkAt=Instance.GetGameTime()+.5;
    reportAt=checkAt+.2;
});
Instance.OnActivate(setup);
Instance.OnScriptReload({after:setup});

// The game supplies cosmetic details. Preserve existing non-default instances and
// use only the active side's own melee class for late inventory synchronization.
function sideMelee(c,side) {
    try {
        const data=c.GetWeaponDataForLoadoutSlot(CSLoadoutSlot.MELEE,side);
        if(data && data.GetGearSlot()===KNIFE && data.GetType()===CSWeaponType.KNIFE) {
            const raw=data.GetName();
            if(typeof raw==="string" && /^[a-zA-Z0-9_]+$/.test(raw)) return raw.startsWith("weapon_") ? raw : "weapon_"+raw;
        }
    } catch(e) {}
}
function knifeClass(w) {
    try {return ok(w) ? w.GetData().GetName() : "empty";} catch(e) {return "loading";}
}
function resetNonMelee(p) {
    // Only remove unwanted spawn items. No full-loadout wipe, even during error recovery.
    for(const slot of [PRIMARY,SECONDARY,MED,KIT,CSGearSlot.C4]) {
        for(let i=0;i<6;i++) {
            const w=p.FindWeaponBySlot(slot);
            if(!ok(w) || w===p.FindWeaponBySlot(KNIFE)) break;
            try {
                if(slotOf(w)===KNIFE || w.GetData().GetType()===CSWeaponType.KNIFE) break;
                removeOne(w,p);
            } catch(e) {break;}
            if(p.FindWeaponBySlot(slot)===w) break;
        }
    }
}
function standardMelee(name) {return name==="weapon_knife_t" || name==="weapon_knife";}
function observeKnife(p,c,s,t) {
    if(t<s.knifeAt) return;
    const knife=p.FindWeaponBySlot(KNIFE);
    const team=p.GetTeamNumber();
    const profile=sideMelee(c,team);
    const held=knifeClass(knife);
    if(s.knifeSeen!==held || s.knifeProfile!==profile) {
        log("Melee: team="+team+", equipped="+(profile||"unreported")+", held="+held+", source="+(s.knifeSource||"CS2 spawn")+".");
        s.knifeSeen=held;s.knifeProfile=profile;
        s.stableSince=t;
    }
    s.knifeAt=t+(t<s.knifeFastUntil ? .15 : 1.5);
    if(p.IsBuyMenuOpen()) return;
    // The account loadout can arrive after a default knife. Accept only the current
    // side's stable, non-default MELEE slot. Never replace an already-custom instance.
    const replaceDefault=ok(knife) && standardMelee(held) && profile &&
        !standardMelee(profile) && profile!==held && s.knifeTried!==profile && t-s.stableSince>=.18;
    if(ok(knife) && !replaceDefault) return;
    if(!ok(knife) && (t<s.knifeDeadline || s.knifeAttempts>=3)) return;
    const active=p.GetActiveWeapon();
    const select=(!ok(active) || active===knife);
    const base=team===2 ? "weapon_knife_t" : "weapon_knife";
    const wanted=profile || base;
    if(replaceDefault){
        if(sideMelee(c,team)!==profile || p.FindWeaponBySlot(KNIFE)!==knife || !standardMelee(knifeClass(knife))) return;
        s.knifeTried=profile;
        log("Late loadout received; refreshing the default melee slot from the equipped item.");
        p.DestroyWeapon(knife);
    }else if(ok(p.FindWeaponBySlot(KNIFE)))return;
    s.knifeAttempts++;
    s.knifeSource=replaceDefault?"loadout sync":"empty slot";
    s.knifeAt=t+.12;
    if(!ok(p.FindWeaponBySlot(KNIFE))){
        try {p.GiveNamedItem(wanted,select);}catch(e){log("Equipped melee not resolved: "+e);}
        if(!ok(p.FindWeaponBySlot(KNIFE)) && wanted!==base) {
            try {p.GiveNamedItem(base,select);}catch(e){log("Default melee unavailable: "+e);}
        }
    }
    const updated=p.FindWeaponBySlot(KNIFE);
    if(!select && ok(active) && p.GetActiveWeapon()!==active) p.SwitchToWeapon(active);
    if(select && ok(updated) && p.GetActiveWeapon()!==updated) p.SwitchToWeapon(updated);
    log("Melee synchronization: equipped="+wanted+", held="+knifeClass(updated)+".");
}
function welcome(p,c,t) {
    ensureRules();
    resetNonMelee(p);
    const original=p.FindWeaponBySlot(KNIFE);
    if(ok(original) && p.GetActiveWeapon()!==original) {
        try {p.SwitchToWeapon(original);}catch(e){}
    }
    const balance=c.GetMoneySpendableNow();
    if(balance < WALLET) c.AddMoneySpendableNow(WALLET-balance);
    if(flying(p)) land(p,{});
    const s={slot:c.GetPlayerSlot(),knifeAttempts:0,knifeAt:t,knifeDeadline:t+.45,knifeFastUntil:t+18,pending:new Map(),lastKitAt:-100,lastSize:1,showing:"",spawn:{...p.GetAbsOrigin()},ghost:false,next:t+.3,last:PRIMARY,menu:false,cash:c.GetMoneySpendableNow(),armor:p.GetArmor(),helmet:p.HasHelmet()};
    people.set(p,s);
    getPanel(t);
    log("Ready. Balance "+s.cash+". B for the buy menu, R for the medical prop, Shift+R for flight.");
    checkAt=t+.4;
    reportAt=t+.7;
    return s;
}
function medical(p,s) {
    const active=p.GetActiveWeapon(), kit=p.FindWeaponBySlot(MED) || p.FindWeapon(propName);
    if(ok(kit) && ok(active) && slotOf(active)===MED) {
        const last=p.FindWeaponBySlot(s.last) || p.FindWeaponBySlot(s.last===PRIMARY ? SECONDARY : PRIMARY) || p.FindWeaponBySlot(KNIFE);
        p.DestroyWeapon(kit);
        if(checkItem(last,p)) p.SwitchToWeapon(last);
        log("Medical prop put away.");
        return;
    }
    if(ok(active) && (regular(slotOf(active)) || slotOf(active)===KNIFE || slotOf(active)===KIT)) s.last=slotOf(active);
    if(!ok(kit)) p.GiveNamedItem(propName,true);
    const tool=p.FindWeaponBySlot(MED) || p.FindWeapon(propName);
    if(checkItem(tool,p)) {
        p.SwitchToWeapon(tool);
        log("Medical prop ready.");
    }
}
// Map-only free flight. Use server pawn movement, not console binds or global cheats.
// Exit onto a walkable surface using the full standing hull, including the head.
const still = {x:0,y:0,z:0};
const flying = p => p.GetMoveType() === CSMoveType.NOCLIP;
function floorNear(p,point,depth) {
    if(!point) return;
    for(const lift of [2,18,42]) {
        const start={x:point.x, y:point.y, z:point.z+lift};
        const end={x:start.x, y:start.y, z:point.z-depth};
        const hit=Instance.TracePlayer({player:p,start,end,isDucked:false});
        if(hit.startedInSolid || !hit.didHit || hit.normal.z < .71) continue;
        const foot={x:hit.end.x,y:hit.end.y,z:hit.end.z+1};
        const room=Instance.TracePlayer({player:p,start:foot,isDucked:false});
        if(!room.startedInSolid && !room.didHit) return foot;
    }
}
// The player may be inside a wall, in mid-air, or outside the scenic shell.
function land(p,s) {
    const here=p.GetAbsOrigin();
    let pt=floorNear(p,here,5300);
    if(!pt) {
        for(const [dx,dy] of [[36,0],[-36,0],[0,36],[0,-36],[36,36],[-36,36],[36,-36],[-36,-36]]) {
            pt=floorNear(p,{x:here.x+dx,y:here.y+dy,z:here.z},160);
            if(pt) break;
        }
    }
    let reason="local";
    if(!pt) {pt=floorNear(p,s.home,180);reason="takeoff";}
    if(!pt) {pt=floorNear(p,s.spawn,160);reason="start";}
    // The running track spawn is clear in the shared F geometry, even if a trace fails.
    if(!pt) {pt={x:157.4804,y:-1705.5127,z:11.811};reason="track";}
    p.Teleport({position:pt,velocity:still});
    p.SetMoveType(CSMoveType.WALK);
    s.origin=undefined;
    s.ghost=false;
    s.home=undefined;
    log("Ghost OFF. Landing "+reason+", walk="+(p.GetMoveType()===CSMoveType.WALK)+".");
}
function toggleFlight(p,s,t) {
    if(flying(p) || s.ghost) {land(p,s);return;}
    const here=p.GetAbsOrigin();
    s.home=floorNear(p,here,320) || s.spawn;
    s.origin={x:here.x,y:here.y,z:here.z};
    p.SetMoveType(CSMoveType.NOCLIP);
    p.Teleport({velocity:still});
    s.ghost=flying(p);
    s.verifyAt=t+.3;
    log("Ghost ON. Free flight="+s.ghost+".");
}
function verifyFlight(p,s,t) {
    if(!s.ghost || !s.origin || t<s.verifyAt) return;
    s.verifyAt=t+.25;
    if(!flying(p)) {
        s.ghost=false;s.origin=undefined;
        log("Flight no longer active.");
        return;
    }
    const at=p.GetAbsOrigin();
    if(Math.hypot(at.x-s.origin.x,at.y-s.origin.y,at.z-s.origin.z)>80) {
        log("Free movement confirmed.");
        s.origin=undefined;
    }
}

function update(p,c,t) {
    const s=people.get(p) || welcome(p,c,t);
    try {observeKnife(p,c,s,t);} catch(e) {s.knifeAt=t+3;log("Melee observation skipped: "+e);}
    for(const slot of heldSlots) {
        if(slot===KNIFE) continue;
        const item=p.FindWeaponBySlot(slot);
        if(ok(item)) checkItem(item,p);
    }
    const current=p.GetActiveWeapon();
    if(ok(current) && !heldSlots.includes(slotOf(current))) checkItem(current,p);
    verifyFlight(p,s,t);
    try {verifyEntry(p,t);} catch(err) {entryReported=true;log("Entry timer unavailable: "+err);}
    const open=p.IsBuyMenuOpen();
    if(s.menu!==open) {
        s.menu=open;
        log("Buy menu "+(open?"opened":"closed")+". Balance "+c.GetMoneySpendableNow()+".");
    }
    const cash=c.GetMoneySpendableNow(), armor=p.GetArmor(), helmet=p.HasHelmet();
    if(cash!==s.cash || s.armor!==armor || s.helmet!==helmet) {
        log("Budget "+s.cash+" -> "+cash+", armor "+armor+", helmet "+helmet+".");
        s.cash=cash;s.armor=armor;s.helmet=helmet;
    }
    const shown=ok(current) ? nameOf(current) : "";
    if(shown!==s.showing) {
        if(ok(current) && slotOf(current)===KIT) log("Selected utility display: "+shown+".");
        s.showing=shown;
    }
    if(ok(current) && slotOf(current)===KIT && display.has(shown)) {
        s.lastKit=shown;s.lastKitAt=t;s.lastSize=sizeOf(current);
    }
    // UI/return failures cannot wipe unrelated inventory or immobilize the player.
    try {updateReceipt(s,t);} catch(e) {if(!s.warningFx){log("Effect service: "+e);s.warningFx=true;}}
    try {serviceReturns(p,s,t,open,current);}
    catch(e){if(!s.returnWarning){log("Return service: "+e);s.returnWarning=true;}}
    if(!open && t>=s.next && p.WasInputJustPressed(CSInputs.RELOAD)) {
        s.next=t+.3;
        if(p.IsInputPressed(CSInputs.WALK) || p.WasInputJustPressed(CSInputs.WALK)) toggleFlight(p,s,t);
        else medical(p,s);
    }
}
Instance.SetThink(()=>{
    const t=Instance.GetGameTime();
    Instance.SetNextThink(t);
    if(t>=checkAt) {ensureRules(); checkAt=t+30;}
    if(t>=reportAt) {
        reportAt=Infinity;
        log("Rules "+["mp_buy_anywhere","mp_buytime","mp_team_intro_time","mp_freezetime","mp_warmup_offline_enabled"].map(k=>k+"="+getSetting(k)).join(" ")+".");
    }
    for(const c of Instance.GetAllPlayerControllers()) {
        const p=c.GetPlayerPawn();
        if(!ok(p) || !p.IsAlive() || p.GetTeamNumber()<2) continue;
        try {update(p,c,t);}
        catch(e) {
            const previous=people.get(p);
            cleanup(previous);
            try {resetNonMelee(p);}catch(err){}
            if(!previous?.failed) log("Inventory fallback: "+e);
            people.delete(p);
        }
    }
    for(const p of people.keys()) if(!ok(p)||!p.IsAlive()) {cleanup(people.get(p));people.delete(p);}
});
