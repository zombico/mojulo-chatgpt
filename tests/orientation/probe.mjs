// Study 10. Exercise the installed CLI in a disposable Work workspace.
// This checks tool behaviour, not a language model's ability to choose a tool.
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { readFileSync, statSync } from 'node:fs';
import { join, resolve } from 'node:path';

const [location, mode] = process.argv.slice(2);
assert(location && (!mode || mode === '--build'), 'Provide a disposable workspace path and optional --build');
const cwd = resolve(location);
const launcher = join(cwd, '.mojulo-runtime/bin/mojulo-work');
const provenance = JSON.parse(readFileSync(join(cwd, '.mojulo-runtime/mojulo-version.json')));
function run(...args) {
  const out = execFileSync(launcher, args, { cwd, encoding: 'utf8', stdio: ['ignore', 'pipe', 'inherit'],
    maxBuffer: 8 * 1024 * 1024 });
  console.log(args.slice(0, 2).join(' '), Buffer.byteLength(out), 'stdout bytes');
  return out;
}
function call(name, input) {
  const result = JSON.parse(run('call', name, '--json', JSON.stringify(input)));
  assert.equal(result.ok, true, name);
  return result;
}
assert.equal(run('--version').trim(), 'mojulo ' + provenance.version);
console.log(provenance.version, provenance.selectedFrom);
assert.match(run('orient'), /design_game/);
assert.match(run('call', 'forward_context'), /update_sketch/);
const help = run('help', 'design_game');
const start = call('design_game', { world: { name: 'Midnight Picnic' } });
assert.equal(start.stored, false);
assert(start.producer.ask.trim());
const race = call('get_game_vocab', { id: 'gameworld-quick-race' });
console.log('Explicit quick.world.id guidance', { schema: help.includes('quick.world.id'),
  card: race.card.body.includes('quick.world.id') });
if (mode === '--build') {
  const draft = call('design_game', { quick: { goal: 'race', world: { id: 'boardwalk' },
    track: 'loop', ride: 'car', laps: 1 } });
  const ref = draft.ran.find(part => part.key === 'game')?.ref;
  assert(ref && ref !== draft.ref);
  const game = call('export_game', { ref });
  assert.equal(game.ref, ref);
  assert(game.files.some(f => f.file === 'game.html'));
  assert(game.files.some(f => f.file === 'recipe/game.json'));
  assert(game.files.some(f => /^levels\/.+\.html$/.test(f.file)));
  for (const f of game.files) assert.equal(statSync(join(game.dir, f.file)).size, f.bytes, f.file);
  console.log('Verified', game.files.length, 'files for', ref);
}
