// Materialize only the stock figure, never the work room or its mechanics.
import { writeFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { pathToFileURL } from 'node:url'
const moduleAt = path => import(pathToFileURL(resolve(process.argv[2], 'control', path)))
const { registerMojuloLoader } = await moduleAt('scripts/register-loader.mjs')
await registerMojuloLoader()
const { workRoom } = await moduleAt('lib/graph/gameworld/work-room.js')
const { manifest } = workRoom({}, { cast: 'toon' })
const { body } = manifest.entities.find(e => e.pilotable)
writeFileSync(resolve(process.argv[3], 'cast.json'), JSON.stringify({ figures: manifest.figures, body }))
