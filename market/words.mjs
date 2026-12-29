// Teaches the tool whether an order wants only words (a caption, a plan) or work: a thing to look at, print or click, or files to change.
// Run: node market/words.mjs   (writes market/words-en.json and words-th.json, read by only_words() in skill_reflex.py)
// Examples: words.tsv, many of them pairs that differ only in what is asked for, and some orders of learn.mjs, whose jobs want words except slides and websites.
import fs from 'node:fs'
import { learn } from './learn.mjs'
const at = f => new URL(f, import.meta.url), tsv = f => fs.readFileSync(at(f), 'utf8').trim().split('\n').map(l => l.split('\t'))
const own = tsv('words.tsv'), some = (rows, n, kind) => Array.from({ length: n }, (_, i) => [kind, rows[Math.floor(i * rows.length / n)][1]])
for (const [lang, file] of [['en', 'en/orders.tsv'], ['th', 'orders.tsv']]) {
  const jobs = tsv(file).filter(([job]) => !['none', 'app', 'carousel'].includes(job)), made = ([job]) => ['slides', 'web'].includes(job)
  const { size, ids, step, b, w } = learn([...own.filter(r => r[0] === lang).map(r => r.slice(1)), ...some(jobs.filter(r => !made(r)), 100, 'words'), ...some(jobs.filter(made), 100, 'work')], 32768)
  fs.writeFileSync(at(`words-${lang}.json`), JSON.stringify({ size, ids, step: +step.toFixed(5), b: b.map(x => +x.toFixed(4)), w: Buffer.from(w).toString('base64') }) + '\n')
}
