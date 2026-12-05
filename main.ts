import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

// The Friday 4 December 2026 page is drawn ahead of time by front/draw.ps1 and
// committed as entry.png; the offline contest run copies those exact bytes.
const image = readFileSync(new URL('./entry.png', import.meta.url));

// Refuse to hand in anything the gate would reject: a PNG of at most
// 1024 x 1024 pixels and 1 MiB.
const signature = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!image.subarray(0, 8).equals(signature)) throw new Error('entry.png is not a PNG');
const width = image.readUInt32BE(16);
const height = image.readUInt32BE(20);
if (width > 1024 || height > 1024 || image.length > 1048576) {
  throw new Error(`entry.png breaks the limits: ${width}x${height}, ${image.length} bytes`);
}

const output = process.env.MAKEFUN_OUTPUT_DIR || '/output';
mkdirSync(output, { recursive: true });
writeFileSync(join(output, 'entry.png'), image);
console.log(`wrote ${join(output, 'entry.png')} (${image.length} bytes)`);
