## cast
For an animated lead, load local cast.json programmatically. Copy its figures to overrides.figures and its body to the pilot's body. Feet at z=0. Leave room to see the character. Choose who belongs in this place.
## place
Make locations recognizable from the play camera. For shaped terrain replace overrides.faces with [{corners:[[x,y,z],...],fill:"#abcdef",doubleSided:true}] polygons. Layer surfaces at distinct heights. overrides.bg sets the backdrop. Reuse a visual motif for related objects. Sphere body {type:"mesh",shape:"sphere",radius:0.3,color:"#abcdef"}.
## motion
What changes even when the player stands still? Entity rule {type:"mover",from:[x,y,z],to:[x,y,z],period:5,phase:0} eases back and forth. For continuous travel use path:[...points],loop:true,mode:"loop" instead of from/to. Synchronize parts by period and phase.
## voice
Let an action change what the player knows about this place. In mechanics {kind:"call",id:"reply",flag:"heard",on:"errand:done:x",from:"Name",says:"...",ttl:4} speaks once after deliver id x. Use distinct ids and flags. win-when accepts hud:"Stops". create_game accepts shell:"play",front:{tagline:"..."}. Clock rate is game minutes per second. Dusk is 18:00.
