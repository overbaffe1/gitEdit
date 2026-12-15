"""The sanitizer hall: static markup verified against GitHub's Markdown API."""

import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'atlas/samples/sanitizer'
README = ROOT / 'README.md'
DOC = ROOT / 'atlas/sanitizer.md'
START = '<!-- sanitizer:start -->'
END = '<!-- sanitizer:end -->'


def live(text):
    """Fenced snippets and inline code: shown as syntax, never executed here."""
    text = re.sub(r'^```[^\n]*\n.*?^```\s*$', '', text, flags=re.M | re.S)
    return re.sub(r'`[^`\n]*`', '', text)


class Details(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.panels = []
        self.unbalanced = False

    def handle_starttag(self, tag, attrs):
        if tag == 'details':
            opened = dict(attrs)
            self.stack.append(opened)
            self.panels.append(opened)

    def handle_endtag(self, tag):
        if tag == 'details':
            if not self.stack:
                self.unbalanced = True
            else:
                self.stack.pop()


class SanitizerTest(unittest.TestCase):
    def setUp(self):
        self.block = (SRC / 'readme-block.md').read_text(encoding='utf-8')
        self.readme = README.read_text(encoding='utf-8')
        self.live = live(self.block)

    def test_block_registered_once_between_the_panels_and_switchboard(self):
        self.assertEqual(self.readme.count(self.block), 1)
        self.assertEqual(self.block, self.readme[self.readme.index(START):self.readme.index('<!-- switchboard:start -->')])
        self.assertEqual(self.block.count(START), 1)
        self.assertEqual(self.block.count(END), 1)
        self.assertLess(self.readme.index('<!-- exclusive-panel:end -->'), self.readme.index(START))
        self.assertLess(self.readme.index(END), self.readme.index('<!-- switchboard:start -->'))
        cfg = json.loads((SRC / 'config.json').read_text(encoding='utf-8'))
        self.assertRegex(cfg['base_commit'], r'^[a-f0-9]{40}$')

    def test_every_details_starts_open_and_stays_balanced(self):
        p = Details()
        # Feed the live markup: backticked <script> examples would otherwise put
        # the parser into script data mode and swallow the table below.
        p.feed(self.live)
        self.assertFalse(p.unbalanced)
        self.assertEqual(p.stack, [])
        self.assertTrue(p.panels)
        self.assertTrue(all('open' in attrs for attrs in p.panels), p.panels)
        # The gallery rule holds for every line this block starts with.
        for line in self.block.splitlines():
            if line.startswith('<details'):
                self.assertRegex(line, r'^<details\s+open\s*>$')

    def test_no_live_scripts_styles_iframes_or_event_handlers(self):
        self.assertNotRegex(self.live, r'<(?:script|iframe|style|input|form)\b')
        self.assertNotRegex(self.live, r'\bstyle\s*=|\bclass\s*=|\bon\w+\s*=')
        # Escaping is claimed for those tags, not silent removal: they may appear
        # only as prose inside fences or inline code, never as live markup.
        for tag in ('script', 'iframe', 'style'):
            self.assertNotIn(f'<{tag}', self.live)

    def test_links_resolve_and_the_single_fragment_targets_our_anchor(self):
        fragments = []
        for value in re.findall(r'(?:href="|\]\()([^"\s)]+)', self.live):
            u = urlsplit(value)
            if u.netloc or u.scheme:
                continue
            if u.fragment:
                fragments.append(u.fragment)
                self.assertRegex(u.fragment, r'^gitedit-[a-z0-9-]+$')
                self.assertIn(f'<a id="{u.fragment}"></a>', self.readme)
            if u.path:
                target = ROOT / u.path.lstrip('/') if u.path.startswith('/') else ROOT / u.path
                self.assertTrue(target.is_file(), value)
        self.assertEqual(fragments, ['gitedit-sanitizer-demo'])

    def test_hall_carries_every_verified_workaround_and_myth(self):
        for needle in (
            'math-renderer', r'\colorbox', r'\color{', '<mark>', '<ins>', '<strike>',
            '<samp>', '<var>', '<ruby>', 'cellpadding', 'align="left"', 'hspace',
            'clear="all"', 'noshade', '<picture>', 'gitedit-sanitizer-demo',
            'marquee', '<center>', '<font color>', '<abbr title>', 'bgcolor',
            '==так==', 'loading="lazy"', '#gh-dark-mode-only', 'Markdown API',
            '<hr width="200%">', 'width="1200"', 'github-markdown-css',
            'ничего не вышло за край', 'Primer', 'atlas/surfaces.md',
            '<audio>', '<map>', 'autoplay',
            r'\textcolor', r'\boxed', '#FFD182',
            '①', 'underbrace', '#0D1117', 'Ctrl+A', '&#10;', '@overbaffe1',
            'rowspan', '<q>', 'datetime',
            'begin{cases', 'begin{aligned', 'fcolorbox',
        ):
            self.assertIn(needle, self.block, needle)

    def test_browser_delegated_interactivity_and_details_balance(self):
        # Outside the hall sample: keyboard, find-in-page and text fragments.
        stripped = live(self.readme)
        self.assertEqual(
            len(re.findall(r'<details[ >]', stripped)),
            stripped.count('</details>'),
            'каждый details обязан быть закрыт — иначе спрячется остаток README',
        )
        self.assertIn('accesskey=', self.readme)
        self.assertIn('#:~:text=', self.readme)
        self.assertIn('ctrlf-секрет', self.readme)
        self.assertIn('assets/qr-gitedit.svg', self.readme)
        self.assertIn('assets/readme-map.svg', self.readme)
        self.assertIn('assets/poly-frame.stl', self.readme)
        self.assertIn('solid frame_poly', self.readme)
        self.assertIn('assets/toggle-panel.svg', self.readme)
        self.assertIn('assets/poly-frame-spin.svg', self.readme)
        self.assertIn('github.com/search', self.readme)
        self.assertIn('assets/mouse-clicks.wav', self.readme)
        self.assertIn('data-hovercard-url', self.readme)
        # The bleed probes must be live markup, not fenced samples: the parser
        # strips fences, so they only count if they survive into `self.live`.
        self.assertIn('<hr width="200%">', self.live)
        self.assertIn('<video controls width="1200"', self.live)
        # Every dollar sign must pair as math, or prose downstream turns into formulas.
        self.assertEqual(self.readme.count('$') % 2, 0)

    def test_protocol_document_names_method_date_and_sources(self):
        doc = DOC.read_text(encoding='utf-8')
        for needle in (
            'gh api markdown', 'math-renderer', '14 декабря 2026',
            'docs.github.com', 'markdownformatting.com', 'foreignObject',
            '## Границы', 'capability-research.md',
        ):
            self.assertIn(needle, doc, needle)


if __name__ == '__main__':
    unittest.main()
