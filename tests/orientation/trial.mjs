// Prepare one disposable Linux workspace. Only use synthetic prompts here.
// Usage: node tests/orientation/trial.mjs ../mojulo <adapter-commit>
import { execFileSync } from 'node:child_process';
import { chmodSync, mkdirSync, mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const [core, revision] = process.argv.slice(2);
if (!core || !/^[a-f0-9]{7,40}$/.test(revision)) throw Error('Expected core path and adapter commit hash');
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
const r = spawnSync(process.execPath, [${JSON.stringify(resolve(core, 'control/scripts/mcp-stdio.mjs'))}, ...args],
  { stdio: ['inherit', 'pipe', 'pipe'], maxBuffer: 64 * 1024 * 1024 });
if (r.error) throw r.error;
const command = args.slice(0, ['help','call'].includes(args[0]) || args[0]?.startsWith('pack_') ? 2 : 1)
  .map(word => /^[a-zA-Z0-9_-]+$/.test(word) ? word : '[omitted]').join(' ');
if (args[0] !== '--version') require('node:fs').appendFileSync(${JSON.stringify(join(workspace,'calls.jsonl'))},
  JSON.stringify({ command, status: r.status, ...(r.signal ? { signal: r.signal } : {}), stdout: r.stdout.length, stderr: r.stderr.length,
    ms: Math.round(performance.now() - start) }) + '\\n');
process.stdout.write(r.stdout);
process.stderr.write(r.stderr);
process.exitCode = r.status ?? 1;
`);
chmodSync(shim, 0o755);
execFileSync('bash', [join(skill, 'scripts/bootstrap.sh'), workspace], { cwd: workspace });
console.log(JSON.stringify({ workspace, core: git(core,'rev-parse','HEAD').trim(),
  adapter: git(root,'rev-parse',revision).trim(), node: process.version }));
