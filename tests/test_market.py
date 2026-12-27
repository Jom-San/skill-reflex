import sys, unittest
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

    def test_the_published_page_matches_its_source(self):
        self.assertEqual((ROOT / 'docs/market.html').read_text('utf-8'), build.render())

    def test_answers_cannot_bring_code_into_the_page(self):
        out = build.markdown('<img src=x onerror=alert(1)> [a](javascript:alert(1)) `<b>`')
        self.assertNotRegex(out, r'<img|<b>|href')


if __name__ == '__main__': unittest.main()
