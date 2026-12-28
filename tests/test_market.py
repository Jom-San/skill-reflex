import os, re, subprocess, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'market')]
import build, pack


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

    def test_answers_cannot_bring_code_into_the_page(self):
        out = build.markdown('<img src=x onerror=alert(1)> [a](javascript:alert(1)) `<b>`')
        self.assertNotRegex(out, r'<img|<b>|href')


if __name__ == '__main__': unittest.main()
