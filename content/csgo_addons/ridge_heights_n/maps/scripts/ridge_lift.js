// Passenger lifts for the fictional gallery. Coordinates match lift_io.py.
// Movement and collision belong to the solid func_movelinear brushes.
import { Instance, Entities, CSInputs, CSMoveType, Console } from "cs_script/point_script";

const U = 39.3701;
const heights = [0.02, 4.85, 8.40, 11.95, 15.50, 19.05, 22.60, 26.15,
    29.70, 33.25, 36.80, 40.35, 43.90, 47.45, 51.00, 54.55, 58.10];
const qiHeights = [0.02, 4.85, 8.40, 13.57, 16.90, 19.98, 23.06, 26.15,
    29.70, 33.25, 36.80, 40.35, 43.90];

// Limit descending travel to one Source unit per physics step at 64 Hz.
// The solid mover alone carries the passenger. Do not correct position each tick.
const upSpeed = 126, downSpeed = 64;
const gap = 0.69;
const doorX = 82.334;
const lifts = [
    { name: "LiftA", y: -52, dx: 0, count: 17, levels: heights },
    { name: "LiftB", y: -56, dx: 0, count: 17, levels: heights },
    { name: "LiftC", y: -49, dx: 18.04, count: 13, levels: qiHeights }
];
const still = e => Math.abs(e.GetAbsVelocity().z) < 0.5;
const valid = e => e && e.IsValid();
const find = name => Entities.FindByName(name)[0];
const near = (a,b) => Math.abs(a-b) < 0.018;
const height = l => l.car.GetAbsOrigin().z / U;
function nearest(l, z) {
    let n = 0;
    for (let i = 1; i < l.count; ++i)
        if (Math.abs(z - l.levels[i]) < Math.abs(z - l.levels[n])) n = i;
    return n;
}
function docked(l, n) {
    return near(height(l), l.stops[n]) && still(l.car);
}
function doorsAt(l, n, width) {
    const [left, right] = l.doors[n];
    return valid(left) && valid(right) &&
        near(left.GetAbsOrigin().y / U, l.y - 0.345 - width) &&
        near(right.GetAbsOrigin().y / U, l.y + 0.345 + width) &&
        Math.abs(left.GetAbsVelocity().y) < 0.5 && Math.abs(right.GetAbsVelocity().y) < 0.5;
}
function shut(l) {
    return l.doors.every((_, n) => doorsAt(l, n, 0));
}
function setDoors(l, n, open) {
    if (open && !docked(l, n)) return;
    for (const leaf of l.doors[n])
        if (valid(leaf)) leaf.FireInput({ input: open ? "Open" : "Close" });
}
function bind(l, now) {
    l.retry = now + 1;
    l.car = find(l.name);
    l.stops = l.levels.map(h => h + 0.125);
    l.doors = l.stops.map((_, n) => ["L", "R"].map(s =>
        find(l.name + "_" + s + String(n+1).padStart(2,"0"))));
    if (!valid(l.car) || !l.doors.every(d => d.every(valid))) return;
    l.floor = nearest(l,height(l) - 0.125);
    l.goal = l.floor;
    l.queue = [];
    l.ready = true;
    l.mode = "idle";
    l.until = now;
    l.changed = now;
    l.lastHeight = height(l);
    l.onBoard = new Set();
    // On script reload, never assume a car was at the ground floor.
    if (!docked(l, l.floor) || !shut(l)) {
        for (let i = 0; i < l.count; ++i)
            if (!doorsAt(l,i,0) && (i !== l.floor || !docked(l,i))) setDoors(l,i,false);
        if (docked(l,l.floor)) openHere(l,now);
        else {
            l.mode = "recover";
            l.until = now + 1;
        }
    }
    Console.Log("[Heights] " + l.name + " ready with " + l.count + " landings.");
}
function openHere(l, now) {
    if (!docked(l,l.floor)) return;
    l.queue = l.queue.filter(n => n !== l.floor);
    l.mode = "opening";
    l.changed = now;
    setDoors(l,l.floor,true);
}
function request(l, n, rider, now) {
    if (n < 0 || n >= l.count) return;
    if (n === l.floor && l.mode !== "moving" && docked(l,n)) {
        if (l.mode === "open") l.until = now + 6;
        else if (l.mode !== "opening") openHere(l, now);
        return;
    }
    if (l.mode === "moving" && l.goal === n) return;
    if (rider) {
        l.queue = l.queue.filter(k => k !== n);
        l.queue.unshift(n);
        if (l.mode === "open") l.until = now + 0.9;
    } else if (!l.queue.includes(n)) l.queue.push(n);
}
// Three columns. Only cells with a numbered button can request a destination.
function selectedFloor(pawn, l) {
    const eye = pawn.GetEyePosition(), a = pawn.GetEyeAngles();
    const yaw = a.yaw * Math.PI / 180, pitch = a.pitch * Math.PI / 180;
    const forward = Math.cos(yaw);
    if (forward > -0.12) return -1;
    const distance = (79.817 + l.dx - eye.x / U) / forward;
    if (distance <= 0 || distance > 3.3) return -1;
    const col = Math.round((eye.y / U + Math.sin(yaw)*distance - l.y)/0.37) + 1;
    const row = Math.round((eye.z / U - Math.tan(pitch)*distance - l.z - 0.695)/0.23);
    const floor = row * 3 + col;
    return col >= 0 && col < 3 && row >= 0 && floor < l.count ? floor : -1;
}
function rescue(l, pawn, n) {
    // Only used for a stalled mover or a pawn that has lost the floor.
    pawn.Teleport({position: {x:(84.55+l.dx)*U, y:l.y*U, z:(l.levels[n]+0.07)*U},
                   velocity: {x:0, y:0, z:0}});
    l.onBoard.delete(pawn);
}
function checkPlayer(l, p, now) {
    const localX = p.x - l.dx;
    const dx = localX - doorX, dy = Math.abs(p.y - l.y);
    if (dy > 1.68 || localX < 79.56 || localX > 85.2) return;
    const n = nearest(l,p.z);
    const inside = dx < 0 && dy < 1.38;
    const onDeck = p.z >= l.z - 0.15 && p.z < l.z + 1.15;
    if (inside) {
        if (!onDeck) {
            if (p.z < l.z - 0.25 || p.z > l.z + 2.75) rescue(l,p.pawn,n);
            return;
        }
        l.onBoard.add(p.pawn);
    }
    if (Math.abs(dx) < 0.58 && dy < 1.17 &&
        p.z > l.levels[l.floor] - 0.24 && p.z < l.levels[l.floor] + 2.58)
        l.obstructed = true;
    if (!p.use) return;
    if (inside) {
        const selection = selectedFloor(p.pawn, l);
        if (selection >= 0) request(l,selection,true,now);
        else if (l.mode !== "moving") request(l,l.floor,true,now);
    } else if (dx >= 0 && Math.abs(p.z - l.levels[n]) < 0.86) {
        request(l,n,false,now);
    }
}
function startRide(l, now, target) {
    if (target < 0 || target >= l.count || !shut(l) || !still(l.car)) return false;
    const travel = l.stops[l.count-1] - l.stops[0];
    l.mode = "moving";
    l.goal = target;
    l.lastHeight = height(l);
    l.changed = now;
    const speed = l.stops[target] < l.lastHeight ? downSpeed : upSpeed;
    l.car.FireInput({input:"SetSpeed", value:speed});
    l.car.FireInput({input:"SetPosition", value:String((l.stops[target]-l.stops[0])/travel)});
    Console.Log("[Heights] " + l.name + " target " + (target + 1) + "F, speed " + speed);
    return true;
}
function advance(l, now, people) {
    if (!l.ready || !valid(l.car)) {
        l.ready = false;
        if (now >= l.retry) bind(l, now);
        return;
    }
    l.z = height(l);
    l.obstructed = false;
    l.onBoard.clear();
    for (const p of people) checkPlayer(l,p,now);
    if (l.mode === "moving") {
        if (docked(l,l.goal)) {
            l.floor = l.goal;
            Console.Log("[Heights] " + l.name + " arrived at " + (l.floor + 1) + "F.");
            openHere(l,now);
        } else if (Math.abs(l.z - l.lastHeight) > 0.007) {
            l.changed = now;
            l.lastHeight = l.z;
        } else if (now - l.changed > 2.5) {
            // A blocked car must not open between floors.
            for (const pawn of l.onBoard) rescue(l,pawn,l.floor);
            l.mode = "recover";
            l.until = now + 0.5;
            l.queue = [];
            Console.Log("[Heights] " + l.name + " motion interrupted, checking landing.");
        }
        return;
    }
    if (l.mode === "recover") {
        if (now < l.until) return;
        const n = nearest(l,l.z-0.125);
        if (docked(l,n) && shut(l)) { l.floor=n; l.mode="idle"; }
        else if (!startRide(l,now,n)) {
            l.until = now + 1;
            if (!l.doors.every(d => d.every(valid))) l.ready=false;
        }
        return;
    }
    if (!docked(l,l.floor)) {
        setDoors(l,l.floor,false);
        l.mode="recover";
        l.until=now+1;
        return;
    }
    if (l.mode === "opening") {
        if (doorsAt(l,l.floor,gap)) {
            l.mode = "open";
            l.until = now + 6;
        } else if (now - l.changed > 2.4) {
            if (!l.doors[l.floor].every(valid)) l.ready=false;
            else openHere(l,now);
        }
        return;
    }
    if (l.mode === "open") {
        if (l.obstructed) l.until = Math.max(l.until,now + 1);
        if (now >= l.until) {
            l.mode = "closing";
            l.changed = now;
            setDoors(l,l.floor,false);
        }
        return;
    }
    if (l.mode === "closing") {
        if (l.obstructed) { openHere(l,now); return; }
        if (doorsAt(l,l.floor,0)) l.mode = "idle";
        else {
            if (now - l.changed > 2.4) openHere(l,now);
            return;
        }
    }
    if (l.mode === "idle" && l.queue.length) {
        if (l.queue[0] === l.floor) openHere(l,now);
        else if (startRide(l,now,l.queue[0])) l.queue.shift();
        else {
            // No departure with an unverified hall door, even at another level.
            l.ready=false;
            l.retry=now+0.5;
        }
    }
}
function reset() {
    for (const l of lifts) { l.ready=false; l.retry=0; }
    Instance.SetNextThink(Instance.GetGameTime());
}
Instance.OnActivate(reset);
Instance.OnRoundStart(reset);
Instance.OnScriptReload({after:reset});
Instance.SetThink(() => {
    const now = Instance.GetGameTime();
    Instance.SetNextThink(now);
    const people=[];
    for (const controller of Instance.GetAllPlayerControllers()) {
        const pawn=controller.GetPlayerPawn();
        if (!valid(pawn) || !pawn.IsAlive() || pawn.GetMoveType()===CSMoveType.NOCLIP) continue;
        const p=pawn.GetAbsOrigin();
        people.push({pawn,x:p.x/U,y:p.y/U,z:p.z/U,use:pawn.WasInputJustPressed(CSInputs.USE)});
    }
    for (const l of lifts) advance(l,now,people);
});
