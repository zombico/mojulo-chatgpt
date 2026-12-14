// Run after the participant stops. One trial.mjs workspace per argument.
// Print one JSON record per workspace, in argument order, without temporary paths.
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import assert from 'node:assert/strict';

const workspaces = process.argv.slice(2);
assert(workspaces.length, 'Supply one or more trial workspace paths');
for (const root of workspaces) {
  const skill = readFileSync(join(root, 'skill/SKILL.md'));
  const skillHash = createHash('sha256').update(skill).digest('hex');
  const calls = readFileSync(join(root, 'calls.jsonl'), 'utf8').split('\n').filter(Boolean).map(JSON.parse);
  const total = key => calls.reduce((sum, call) => sum + call[key], 0);
  const first = name => {
    const index = calls.findIndex(c => c.status === 0 && c.command === name);
    return index < 0 ? null : index + 1;
  };
  console.log(JSON.stringify({
    skillHash, count: calls.length, stdout: total('stdout'), stderr: total('stderr'),
    nonzero: calls.filter(c => c.status !== 0).length,
    firstExportCommandOk: first('call export_game'),
    calls: calls.map(({ command, status, signal, stdout, stderr, group, card, listed, queued }) =>
      ({ command, status, signal, stdout, stderr, group, card, listed, queued })),
  }));
}
