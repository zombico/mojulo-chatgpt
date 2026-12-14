// Synthetic glyph-map diagnostic. Read the same door positions as the gameworld runner.
import { readFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { pathToFileURL } from 'node:url'

const load = path => import(pathToFileURL(resolve(process.argv[2], 'control', path)))
const { registerMojuloLoader } = await load('scripts/register-loader.mjs')
await registerMojuloLoader()
const { gridEnds } = await load('lib/graph/level/grid-ends.js')
const map = JSON.parse(readFileSync(process.argv[3], 'utf8'))
if (map.kind !== 'map' || !map.level?.grid) throw Error('Expected a glyph map manifest')
const { places, spawn } = gridEnds(map.level)
const stops = map.game.mechanics.filter(m => m.kind === 'deliver').map(m => {
  if (m.half || m.planar === false) throw Error('Expected circular planar deliveries')
  const radius = m.radius ?? 2
  const distances = places.map(p => ({
    place: p.id, use: p.use, door: p.at,
    distance: Math.hypot(p.at[0] - m.at[0], p.at[1] - m.at[1])
  })).sort((a, b) => a.distance - b.distance)
  const nearest = distances[0]
  return { id: m.id, at: m.at, radius, nearest, coversNearestDoor: !!nearest && nearest.distance <= radius }
})
console.log(JSON.stringify({ spawn, stops }, null, 2))
