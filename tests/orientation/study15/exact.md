## plan
Mark distinct stops visibly. Each pays once. HUD progress.
## build
compose_world {"base":"controllable","title":"...","overrides":{"entities":[],"camera":{"rule":"overhead","target":"p","dist":18,"height":25},"game":{"levelRef":"job","on":{"dusk":{"end":"fail"}},"mechanics":[]}}}
Pilot {id:"p",pilotable:true,transform:{pos:[0,0,0.7]},rule:{type:"walk",speed:6},body:{type:"mesh",shape:"box",size:[1,1,1],color:"#de5533"}}. Static rule:{type:"static"}, omit pilotable. z up.
overrides.game.mechanics:
{kind:"collect",into:"bag",pickups:[{item:"a",at:[1,0,0],radius:2}]}
{kind:"deliver",id:"x",at:[5,0,0],radius:2,wants:[{item:"a",min:1}],open:true,reward:[{item:"stamp",n:1}]}
{kind:"win-when",when:{var:"held:bag:stamp",gte:2},hud:"Done"}
{kind:"clock",start:15,rate:2}
## finish
create_game {title,levels:[{ref:worldRef,title}],store:{slices:[{name:"bag",kind:"inventory"}]},allow_unaudited:true}. export_game {ref:gameRef}. HTTP. Check win and timeout.
