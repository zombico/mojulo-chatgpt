import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, existsSync, mkdirSync, writeFileSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { spawnSync } from 'node:child_process';

const script = resolve('work-plugin/skills/mojulo/scripts/candidate.sh');
const {version} = JSON.parse(readFileSync('work-plugin/plugin.json','utf8'));
const kit = process.env.MOJULO_RC_KIT;

test('candidate needs a matching local archive and preserves the stable workspace', {
  skip: process.versions.node.split('.')[0] !== '24' || process.platform !== 'linux'
}, () => {
  const dir = mkdtempSync(join(tmpdir(), "mojulo ' RC "));
  const stable = join(dir,'.mojulo-runtime');
  const run = (...args) => spawnSync('bash',[script,dir,...args],{encoding:'utf8',timeout:120000});
  const rc = join(dir,'.mojulo-rc',version);
  try {
    mkdirSync(stable);
    const marker = join(stable,'mojulo-version.json');
    writeFileSync(marker,'{"version":"3.3.0"}');
    assert.match(run().stderr,/Supply the local/);
    assert.match(run(marker).stderr,/Wrong kit checksum/);
    assert.equal(existsSync(rc),false);
    if (kit) {
      const first = run(kit);
      assert.equal(first.status,0,first.stderr);
      assert.equal(run().status,0);
      const command = join(rc,'bin/mojulo-work');
      const check = spawnSync(command,['--version'],{encoding:'utf8'});
      assert.equal(check.stdout.trim(),'mojulo '+version);
    }
    assert.equal(JSON.parse(readFileSync(marker,'utf8')).version,'3.3.0');
    assert.equal(existsSync(join(dir,'.mojulo')),false);
  } finally {
    rmSync(dir,{recursive:true,force:true});
  }
});
