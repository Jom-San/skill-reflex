// Teaches the page which job an order asks for, from example orders. Run: node market/learn.mjs   (writes docs/market-pick.js)
// MARKET=en teaches the English page from en/orders.tsv: one picker per language, a mixed one reads both worse.
// The scoring code is read from page.html, so what is measured here is what the page does.
import fs from 'node:fs'
const HERE = new URL('.', import.meta.url).pathname, page = fs.readFileSync(HERE + 'page.html', 'utf8')
export const { bits, guess, parts, SURE } = new Function(page.split('/*<pick>*/')[1].split('/*</pick>*/')[0] + ';return{bits,guess,parts,SURE}')()
const SIZE = 8192, ROUNDS = 30, LANG = process.env.MARKET || ''

export function learn(rows) {
  const ids = [...new Set(rows.map(r => r[0]))].sort(), K = ids.length, X = rows.map(r => bits(r[1], SIZE)), Y = rows.map(r => ids.indexOf(r[0]))
  const W = new Float32Array(SIZE * K), G = new Float32Array(SIZE * K).fill(1e-3), b = new Array(K).fill(0), p = new Float64Array(K), order = rows.map((_, i) => i)
  let seed = 7; const random = () => (seed = seed * 16807 % 2147483647) / 2147483647
  for (let e = 0; e < ROUNDS; e++) {
    for (let i = order.length - 1; i > 0; i--) { const j = Math.floor(random() * (i + 1));[order[i], order[j]] = [order[j], order[i]] }
    for (const i of order) {
      const f = X[i], v = 1 / Math.sqrt(f.length || 1)
      for (let k = 0; k < K; k++) p[k] = b[k]
      for (const x of f) for (let k = 0, w = x * K; k < K; k++) p[k] += W[w + k] * v
      const m = Math.max(...p); let z = 0; for (let k = 0; k < K; k++) z += p[k] = Math.exp(p[k] - m)
      for (let k = 0; k < K; k++) {
        const g = p[k] / z - (k === Y[i] ? 1 : 0); b[k] -= .02 * g; if (Math.abs(g) < 1e-3) continue
        for (const x of f) { const w = x * K + k, d = g * v + 2e-5 * W[w]; G[w] += d * d; W[w] -= .2 * d / Math.sqrt(G[w]) }
      }
    }
  }
  // four bits a weight: -7 to 7
  const top = Float32Array.from(W, Math.abs).sort()[Math.floor(W.length * .9995)], step = top / 7, w = new Uint8Array(Math.ceil(W.length / 2))
  W.forEach((x, i) => { w[i >> 1] |= Math.max(-7, Math.min(7, Math.round(x / step))) + 7 << i % 2 * 4 })
  return { size: SIZE, ids, step, b, w }
}

const tsv = f => fs.readFileSync(HERE + f, 'utf8').trim().split('\n').map(l => l.split('\t'))
export function score(M, orders) {
  const r = { one: 0, sure: 0, wrong: 0, choice: 0, n: 0, none: 0, n0: 0, steps: 0, n2: 0, split: 0 }
  for (const [y, q] of orders) {
    const ids = y === 'none' ? [] : y.split('+'), s = guess(M, q), got = parts(M, q)
    if (ids.length > 1) { r.n2++; r.steps += got.join('+') === y; continue }
    if (got.length > 1) r.split++
    const sure = s[0][1] >= SURE
    if (!ids.length) { r.n0++; r.none += got.length < 2 && (!sure || s[0][0] === 'none'); continue }
    r.n++; r.one += s[0][0] === y; const top = s.filter(x => x[0] !== 'none').slice(0, 3).some(x => x[0] === y)
    if (got.length < 2 && sure) s[0][0] === y ? r.sure++ : r.wrong++
    r.choice += got.length < 2 && (sure ? s[0][0] === y : top)
  }
  return `เดาอันดับหนึ่งถูก ${r.one}/${r.n} · หยิบให้เลยถูก ${r.sure} ผิด ${r.wrong} · หยิบถูกหรืออยู่ในสามตัวเลือก ${r.choice}/${r.n} · ไม่มีงานนี้แล้วไม่หยิบมั่ว ${r.none}/${r.n0} · หลายขั้นครบตามลำดับ ${r.steps}/${r.n2} · งานเดียวแต่แตกเป็นหลายขั้น ${r.split}`
}

if (process.argv[1].endsWith('learn.mjs')) {
  const rows = tsv(LANG + '/orders.tsv')
  if (process.argv[2] === 'check') { const held = (_, i) => i % 5 === 0; console.log('กันไว้หนึ่งในห้า:', score(learn(rows.filter((r, i) => !held(r, i))), rows.filter(held))) }
  const M = learn(rows)
  for (const f of process.argv.slice(3)) console.log(f.split('/').pop() + ':', score(M, JSON.parse(fs.readFileSync(f, 'utf8')).map(x => [x.ids.join('+') || 'none', x.q])))
  const P = { size: M.size, ids: M.ids, step: +M.step.toFixed(5), b: M.b.map(x => +x.toFixed(4)) }
  const to = 'docs/market-pick' + (LANG && '-' + LANG) + '.js'
  fs.writeFileSync(HERE + '../' + to, 'PICK=' + JSON.stringify({ ...P, w: Buffer.from(M.w).toString('base64') }))
  console.log(to, Math.round(fs.statSync(HERE + '../' + to).size / 1024), 'KB ·', rows.length, 'คำสั่ง')
}
