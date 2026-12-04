// Entry program for make.fun news-image-20261204.
// Copies the pre-rendered entry.png (drawn by render.py in this repo)
// into the grader's output directory. Standard library only, no network.
import { copyFileSync, mkdirSync, readdirSync, rmSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
for (const name of readdirSync(outDir)) {
  const target = join(outDir, name);
  rmSync(target, { recursive: true, force: true });
}

copyFileSync(src, dst);

const size = statSync(dst).size;
if (size === 0 || size > 1048576) {
  throw new Error(`entry.png size ${size} bytes is outside the allowed range`);
}
console.log(`wrote ${dst} (${size} bytes)`);
