## build
compose_world {base:"controllable",title,overrides:{entities,camera:{rule:"overhead",target:"p"},game:{levelRef:"job",on:{dusk:{end:"fail"}},mechanics:[]}}}
{id:"p",pilotable:true,transform:{pos:[0,0,1]},rule:{type:"walk"},body:{type:"mesh",shape:"box",size:[1,1,1],color:"#ffffff"}} z up. scenery static.
game.mechanics (lowercase ids and items):
{kind:"collect",into:"bag",pickups:[{item:"a",at:[0,0,0]}]}
{kind:"deliver",id:"x",at:[6,0,0],wants:[{item:"a"}],open:true,reward:[{item:"r",n:1}]}
{kind:"win-when",when:{var:"held:bag:r",gte:2}}
{kind:"clock",start:15,rate:2}
create_game {title,levels:[{ref,title}],store:{slices:[{name:"bag",kind:"inventory"}]},allow_unaudited:true}
export_game {ref}
