import json, os, re, subprocess, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'market')]
import build, pack
HUSH = re.compile(json.loads(re.search('(?s)id="data">(.*?)</script>', build.render())[1])['hush'], re.I)  # as it stands in the page, in either language


class Market(unittest.TestCase):
    def test_every_job_can_be_ordered(self):
        for i, x in pack.ITEMS.items():
            text = pack.pack(pack.example(x), [i])
            self.assertNotRegex(text, '[{}]', i)
            self.assertTrue(text.endswith(pack.DATA['tail']), i)
            self.assertTrue(build.sample(i), i)  # every card shows a real answer
            for line in x.get('facts', {}).get('lines', []): self.assertIn('- ' + line, text, i)
        for s in pack.SETS.values():
            text = pack.pack(pack.example(s), s['steps'], True)
            self.assertEqual(len(build.chat(s['id'])), len(s['steps']), s['id'])
            for n, i in enumerate(s['steps'], 1): self.assertIn('\n%d. %s' % (n, pack.ITEMS[i]['name']), text, s['id'])

    def test_real_pieces_stay_on_this_site(self):
        for m in pack.DATA['made']:
            page = (ROOT / 'docs/made' / (m['id'] + '.html')).read_text('utf-8')
            self.assertTrue((ROOT / 'docs/made' / (m['id'] + '.webp')).is_file(), m['id'])
            self.assertNotIn(m['id'], [*pack.ITEMS, *pack.SETS, *(s['id'] for s in pack.DATA['stalls'])])  # one address each
            self.assertEqual(set(re.findall(r'https?://[^/"\'\s<)]+', page)) - {'http://www.w3.org'}, set(), m['id'])
            self.assertNotRegex(page, r'<link|<iframe|<base|@import|=["\']?//', m['id'])

    def test_seasons_come_one_at_a_time(self):
        rows = pack.DATA['season']
        for a, b, order in rows: self.assertRegex(a + b, r'^([01]\d-[0-3]\d){2}$'); self.assertLessEqual(a, b); self.assertTrue(order)
        for x, y in zip(rows, rows[1:]): self.assertLess(x[1], y[0])

    def test_the_published_page_matches_its_source(self):
        self.assertEqual((ROOT / 'docs' / build.PAGE).read_text('utf-8'), build.render())

    def test_english(self):
        """The same checks on the English market, and no Thai word left on its page."""
        if pack.WORDS:
            shown = re.sub(r'(?s)/\*<pick>\*/.*?/\*</pick>\*/|/\*.*?\*/', '', build.render())
            return self.assertEqual(re.findall('[\u0e00-\u0e7f][^<]*', re.sub(r'(?m)\s//.*$', '', shown)), ['ไทย'])
        r = subprocess.run([sys.executable, __file__], env=dict(os.environ, MARKET='en'), capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_private_words_stay_out_of_links(self):
        for s in ('ปวดหัวมาสามวัน', 'ลูกเป็นไข้', 'i have had a headache since monday', 'โทร 081-234-5678', '02-123-4567', '(081) 234-5678', '02.123.4567', '081/234/5678', '０８１２３４５６７８', '081 - 234 - 5678', '081\u2011234\u20115678', '+66 81 234 5678', '(555) 123-4567', '555.123.4567', '๐๘๑ ๒๓๔ ๕๖๗๘', '1-2345-67890-12-3', 'som@shop.com'): self.assertTrue(HUSH.search(s), s)
        for s in ('ขายหมอนยางพารา ใบละ 390', 'เสื้อสีเลือดหมู เปิด 10.30-20.00', 'a painter who teaches on beaches', 'โทร 000-000-0000', 'ขายได้ 1,250,000 บาท', 'แผนปี 2569-2570'): self.assertFalse(HUSH.search(s), s)
        orders = {i: pack.example(x) for i, x in pack.ITEMS.items()} | {m['id']: m['say'] for m in pack.DATA['made']} | {x[2]: x[2] for x in pack.DATA['season']}
        self.assertEqual({i for i, s in orders.items() if HUSH.search(s)}, {'app', 'doctor'})  # every other order needs no pasting

    def test_the_shared_order_box_follows_the_same_rules(self):
        ask = (ROOT / 'docs/ask.js').read_text('utf-8')
        words = ''.join(x + ('' if more else '|') for x, more in re.findall(r'String\.raw`([^`]*)`( \+)?', ask))
        self.assertEqual(words, '|'.join(build.HUSH) + '|')  # the same words stay out of links
        for page in ('market.html', 'market-en.html'): self.assertIn(json.loads(re.search('(?s)id="data">(.*?)</script>', (ROOT / 'docs' / page).read_text('utf-8'))[1])['tail'], ask)
        self.assertEqual(set(re.findall(r'https?://[^/\'"\s]+', ask)), {'https://chatgpt.com', 'https://claude.ai', 'https://gemini.google.com'})
        self.assertNotRegex(ask, 'innerHTML|Storage|cookie|fetch|sendBeacon|XMLHttp')  # what people type goes nowhere else

    def test_answers_cannot_bring_code_into_the_page(self):
        out = build.markdown('<img src=x onerror=alert(1)> [a](javascript:alert(1)) `<b>`')
        self.assertNotRegex(out, r'<img|<b>|href')


if __name__ == '__main__': unittest.main()
