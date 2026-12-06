// news-image-06dec: entry for make.fun "Sum up 6 December's world news in one image".
// The deliverable is entry.png beside this file (a newspaper front page for
// Sunday 6 December 2026, built by build_entry.py). This program only copies
// that finished PNG into the grader's output directory and reports whether
// it fits the gate: a whole PNG or JPEG, at most 1 MiB, at most 1024x1024 px.
// Coordinator note: the front page carries 6 stories (Gaza, Reko Diq, Fort Hood,
// Hormuz F-16, Jikeng tunnel, Gambia marbles) plus an ALSO TODAY strip; the
// masthead date was enlarged after a 300px check showed it too small.
// Node 22, standard library only.
//
// Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const image = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(image, join(outDir, 'entry.png'));

// Gate check, so a bad image is caught locally before submit.
const bytes = statSync(image).size;
const head = readFileSync(image).subarray(0, 32);
const pngMagic = head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47;
const jpegMagic = head[0] === 0xff && head[1] === 0xd8 && head[2] === 0xff;
if (!pngMagic && !jpegMagic) console.error('entry.png is neither a PNG nor a JPEG');
if (bytes > 1048576) console.error(`entry.png is ${bytes} bytes, over the 1 MiB cap`);
if (pngMagic) {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (width > 1024 || height > 1024) console.error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
  else console.error(`entry.png OK: ${bytes} bytes, ${width}x${height}`);
}
