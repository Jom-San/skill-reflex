// Teaches the tool to hear a complaint that asks for nothing ("the order button does nothing"): something of theirs to put right, or only talk.
// Run: node market/fix.mjs   (writes market/fix-en.json and fix-th.json, read by to_fix() in skill_reflex.py)
// Examples: fix.tsv, pairs by the same person about the same thing that differ only in whether anything is left to put right.
import fs from 'node:fs'
import { learn } from './learn.mjs'
const at = f => new URL(f, import.meta.url), rows = fs.readFileSync(at('fix.tsv'), 'utf8').trim().split('\n').map(l => l.split('\t'))
for (const lang of ['en', 'th']) {
  const { size, ids, step, b, w } = learn(rows.filter(r => r[0] === lang).map(r => r.slice(1)), 32768)
  fs.writeFileSync(at(`fix-${lang}.json`), JSON.stringify({ size, ids, step: +step.toFixed(5), b: b.map(x => +x.toFixed(4)), w: Buffer.from(w).toString('base64') }) + '\n')
}
