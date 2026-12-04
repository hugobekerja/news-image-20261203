// Entry point for the News Image bounty of 3 December 2026.
// The finished front page sits beside this file as entry.png.
// The program copies those exact bytes to the output folder, so
// every run writes an identical image, run after run.
import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outputDir, { recursive: true });
copyFileSync(new URL('./entry.png', import.meta.url), join(outputDir, 'entry.png'));
