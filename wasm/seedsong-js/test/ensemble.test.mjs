import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFile } from 'node:fs/promises';
import test from 'node:test';
import { createSeedsong } from '../dist/index.js';

test('music v2 repeats the published four-part ensemble event stream', async () => {
  const vector = JSON.parse(await readFile(new URL('../../../vectors/ensemble-v2.json', import.meta.url)));
  const decoder = await createSeedsong();
  for (let pass = 0; pass < 2; pass++) {
    const music = decoder.generateMusic(vector.options);
    assert.deepEqual(music.sources, vector.sources);
    assert.equal(music.events.length, vector.eventCount);
    assert.equal(createHash('sha256').update(music.sng1).digest('hex'), vector.sng1Sha256);
  }
});
