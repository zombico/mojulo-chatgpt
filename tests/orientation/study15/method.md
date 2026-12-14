## plan
For independent objectives, preserve the chain of cause and effect in one editable level. Identify the source, distinct destinations, evidence each issued once, what wins, and what ends a late run. Let the setting determine how the player reads these. A collection goal alone omits hand-ins.
## build
Use the launcher with call TOOL --json "$(cat input.json)". compose_world takes {base:"controllable",title,overrides:{entities,camera,ground,game}}. Use x,y on the ground, z up. Pilot example {id:"p",pilotable:true,rule:{type:"walk",speed:5,turn:3,stride:2},transform:{pos:[0,0,0.7]},body:{type:"mesh",shape:"box",size:[1,1,1.4],color:"#df7334"}}. Scenery can use rule:{type:"static"}. Camera {rule:"overhead",target:"p",dist:18,height:25}. Keep landmarks clear of triggers.
Game {levelRef:"route",mechanics:[...],on:{dusk:{end:"fail"}}}. Patterns (adapt coordinates and counts):
- {kind:"collect",into:"bag",pickups:[{item:"a",at:[1,2,0],radius:2}]} with one item per destination
- {kind:"deliver",id:"one",at:[4,5,0],radius:2,wants:[{item:"a",min:1}],open:true,reward:[{item:"receipt",n:1}]} unique id per stop
- {kind:"win-when",when:{var:"held:bag:receipt",gte:2},hud:"Stops"} set threshold to number of distinct stops
- {kind:"clock",start:15,rate:2} minutes per second, dusk at 18. Check failure actually fires.
## finish
create_game takes {title,store:{slices:[{name:"bag",kind:"inventory"}]},levels:[{ref:WORLD_REF,title}],allow_unaudited:true} for a manual prototype. export_game takes {ref:GAME_REF}. Redirect large responses to files and extract refs, errors and paths. Keep the inputs and rebuild steps. Serve the export over HTTP. Check early, repeated and final visits and a timeout. Report untested behavior. When a field is uncertain, scope get_game_vocab to its id. Keep artistic decisions yours.
