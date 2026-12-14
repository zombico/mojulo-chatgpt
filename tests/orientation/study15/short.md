## plan
Distinct objectives in one editable world. Give each location a readable landmark, route and interaction. Show progress. Design for early and late outcomes.
## build
compose_world {base:"controllable",title,overrides:{entities,camera:{rule:"overhead",target:"p",dist:18,height:25},game:{levelRef:"job",on:{dusk:{end:"fail"}},mechanics}}}
Entity {id:"p",pilotable:true,transform:{pos:[0,0,0.7]},rule:{type:"walk",speed:6,turn:3,stride:2},body:{type:"mesh",shape:"box",size:[1,1,1],color:"#de5533"}}. Scenery rule:{type:"static"}, omit pilotable. z up. Mechanics examples adapt counts, ids, coords:
{kind:"collect",into:"bag",pickups:[{item:"a",at:[1,0,0],radius:2}]}
{kind:"deliver",id:"x",at:[5,0,0],radius:2,wants:[{item:"a",min:1}],open:true,reward:[{item:"stamp",n:1}]}
{kind:"win-when",when:{var:"held:bag:stamp",gte:2}}
{kind:"clock",start:15,rate:2} dusk at 18 after 90s
## finish
create_game {title,levels:[{ref:worldRef,title}],store:{slices:[{name:"bag",kind:"inventory"}]},allow_unaudited:true} manual prototype. export_game {ref:gameRef}. Serve via HTTP. Verify completion and timeout.
