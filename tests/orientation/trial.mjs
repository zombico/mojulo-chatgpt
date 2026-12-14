// Prepare one disposable Linux workspace. Only use synthetic prompts here.
// Usage: node tests/orientation/trial.mjs ../mojulo <adapter-commit>
import { execFileSync } from 'node:child_process';
import { chmodSync, readFileSync, mkdirSync, mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const [core, revision, group] = process.argv.slice(2);
if (!core || !/^[a-f0-9]{7,40}$/.test(revision)) throw Error('Expected core path and adapter commit hash');
if (group && !['B','C'].includes(group)) throw Error('Expected Study 14 group B or C');
const relations = group === 'C' ? readFileSync(new URL('relations.txt', import.meta.url), 'utf8') : '';
const root = fileURLToPath(new URL('../../', import.meta.url));
const git = (cwd, ...args) => execFileSync('git', args, { cwd, encoding: 'utf8' });
if (git(core, 'status', '--porcelain', '--untracked-files=no')) throw Error('Use a clean core checkout');
const workspace = mkdtempSync(join(tmpdir(), 'studio-'));
const bin = join(workspace, '.mojulo-runtime/node_modules/.bin');
mkdirSync(bin, { recursive: true });
const skill = join(workspace, 'skill');
mkdirSync(join(skill, 'scripts'), { recursive: true });
for (const path of ['SKILL.md', 'scripts/bootstrap.sh']) {
  writeFileSync(join(skill, path), git(root, 'show', revision + ':work-plugin/skills/mojulo/' + path));
}
// Simulate a preinstalled checkout. Bootstrap still generates the real launcher.
const shim = join(bin, 'mojulo');
writeFileSync(shim, `#!/usr/bin/env node
const { spawnSync } = require('node:child_process');
const args = process.argv.slice(2);
const start = performance.now();
const lock = args[0] === '--version' ? '' : ${JSON.stringify(group ? process.env.MOJULO_TRIAL_LOCK || '' : '')};
const r = spawnSync(lock ? 'flock' : process.execPath, [...(lock ? ['-F', lock, process.execPath] : []), ${JSON.stringify(resolve(core, 'control/scripts/mcp-stdio.mjs'))}, ...args],
  { stdio: ['inherit', 'pipe', 'pipe'], maxBuffer: 64 * 1024 * 1024 });
if (r.error) throw r.error;
const command = args.slice(0, ['help','call'].includes(args[0]) || args[0]?.startsWith('pack_') ? 2 : 1)
  .map(word => /^[a-zA-Z0-9_-]+$/.test(word) ? word : '[omitted]').join(' ');
const routing = command === 'orient' || command === 'call forward_context';
const extra = routing && r.status === 0 ? ${JSON.stringify(relations)} : '';
const study = { group: ${JSON.stringify(group)} };
if (study.group && command.endsWith(' get_game_vocab') && r.status === 0) {
  try {
    const {card, cards} = JSON.parse(r.stdout);
    if (typeof card?.id === 'string' && /^[a-z0-9_-]+$/.test(card.id)) study.card = card.id;
    else if (Array.isArray(cards)) study.listed = cards.length;
  } catch {}
}
if (args[0] !== '--version') require('node:fs').appendFileSync(${JSON.stringify(join(workspace,'calls.jsonl'))},
  JSON.stringify({ command, ...study, ...(lock ? { queued: true } : {}), status: r.status, ...(r.signal ? { signal: r.signal } : {}), stdout: r.stdout.length + Buffer.byteLength(extra), stderr: r.stderr.length,
    ms: Math.round(performance.now() - start) }) + '\\n');
process.stdout.write(r.stdout);
if (extra) process.stdout.write(extra);
process.stderr.write(r.stderr);
process.exitCode = r.status ?? 1;
`);
chmodSync(shim, 0o755);
execFileSync('bash', [join(skill, 'scripts/bootstrap.sh'), workspace], { cwd: workspace });
console.log(JSON.stringify({ workspace, group, core: git(core,'rev-parse','HEAD').trim(),
  adapter: git(root,'rev-parse',revision).trim(), node: process.version }));
