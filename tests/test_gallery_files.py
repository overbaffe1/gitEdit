"""The gallery links to exhibit files. Rendering a diagram/model is an explicit choice."""
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SAMPLES = ROOT / 'atlas/samples'
ART = ROOT / 'assets'
README = ROOT / 'README.md'
TEMPLATE = ROOT / 'templates/EXHIBITION-README-TEMPLATE.md'
DOCS = [README, *(ROOT / 'atlas').glob('*.md'), *(ROOT / 'templates').glob('*.md'), ROOT / 'studio/README.md']


def markdown_parts(markdown):
    # Emit live lines and fence languages, not copyable HTML/Mermaid inside ````markdown.
    delimiter = ''
    for line in markdown.splitlines():
        fence = re.fullmatch(r' {0,3}(`{3,}|~{3,})(.*)', line)
        if fence:
            mark, info = fence.groups()
            if not delimiter:
                delimiter = mark
                yield 'fence', info.strip().lower()
            elif mark.startswith(delimiter) and not info.strip():
                delimiter = ''
        elif not delimiter:
            yield 'line', line


def fence_languages(markdown):
    return (value for kind, value in markdown_parts(markdown) if kind == 'fence')


class GalleryFilesTest(unittest.TestCase):
    def test_home_starts_with_art_and_only_recipes_or_exclusive_panel_start_closed(self):
        # Only the explicitly bounded named-accordion demo may start closed outside recipes.
        lines = [value for kind, value in markdown_parts(README.read_text()) if kind == 'line']
        self.assertTrue(lines[0].startswith('<p align="center"><a href="assets/night-shift/fold.gif">'))
        in_recipes = False
        recipe_groups = 0
        exclusive_groups = 0
        in_exclusive = False
        depth = 0
        for line in lines:
            if line == '<!-- exclusive-panel:start -->':
                self.assertFalse(in_exclusive)
                self.assertEqual(depth, 0)
                in_exclusive = True
            elif line == '<!-- exclusive-panel:end -->':
                self.assertTrue(in_exclusive)
                self.assertEqual(depth, 0)
                in_exclusive = False
            if re.match(r'^#{1,3} ', line):
                in_recipes = line == '### Рецепты GitHub Markdown'
                if line.startswith('## ') or in_recipes:
                    self.assertEqual(depth, 0, line)  # no gallery-wide or recipes-wide wrapper
            elif line.startswith('<details'):
                if in_recipes:
                    self.assertEqual(line, '<details>')
                    recipe_groups += 1
                elif in_exclusive:
                    self.assertEqual(line, '<details name="gitedit-motion-desk-v1"' + (' open>' if exclusive_groups == 0 else '>'))
                    exclusive_groups += 1
                else:
                    self.assertRegex(line, r'^<details\s+open\s*>$')
                depth += 1
            elif line.startswith('</details>'):
                depth -= 1
                self.assertGreaterEqual(depth, 0)
        self.assertEqual(depth, 0)
        self.assertGreater(recipe_groups, 0)
        self.assertEqual(exclusive_groups, 3)
        self.assertFalse(in_exclusive)
        self.assertFalse({'# gitEdit', '## Как взять шапку', '## Образцы Markdown'}.intersection(lines))
        self.assertTrue({'## Палитра Markdown', '## Исходники README'} <= set(lines))
        live = '\n'.join(lines)
        self.assertNotIn('issues/new?template=readme-block.yml', live)
        self.assertNotIn('templates/blocks/header.md', live)

    def test_triptych_and_tickets_open_the_right_files(self):
        stops = ['fold.gif', 'weeks-tape.svg', 'moth-projector.svg']
        pictures = dict(zip(['bench-glass.jpg', 'bench-tape.jpg', 'bench-film.jpg'], stops))
        pictures.update({'ticket-fold.svg': stops[1], 'ticket-tape.svg': stops[2], 'ticket-moth.svg': 'bench-master.jpg'})
        for path in (README, TEMPLATE):
            text = path.read_text(encoding='utf-8')
            cards = {Path(src).name: href for href, src in re.findall(r'<a href="([^"]+)"><img src="([^"]+)"', text)}
            for name, dest in pictures.items():
                with self.subTest(path=path, picture=name):
                    self.assertEqual((path.parent / cards[name]).resolve(), ART / 'night-shift' / dest)
            top = text.split('\n## ', 1)[0]
            # A single unbroken row, not three numbered calls to action.
            row, = re.findall(r'<p align="center">([^\n]+)</p>', top)
            self.assertEqual(row.count('</a><a '), 2)
            self.assertEqual(row.count('width="33%"'), 3)
            self.assertEqual(re.findall(r'bench-(glass|tape|film)\.jpg', row), ['glass', 'tape', 'film'])
            self.assertNotRegex(top, r'Выбери прибор|# Ночная смена|\[0[123] ·')
            links = re.findall(r'(?:href="|\]\()([^"\s)]+)', top)
            self.assertIn(ART / 'night-shift/bench-master.jpg', {(path.parent / href).resolve() for href in links})

    def test_no_authored_exhibit_links_to_readme_fragments(self):
        # Scan our authored links, including copyable snippets, not GitHub-generated
        # heading/footnote controls, SVG paint IDs or references to third-party docs.
        for path in [*DOCS, ROOT / 'docs/index.html', ROOT / 'atlas/north.html']:
            text = path.read_text(encoding='utf-8')
            for href in re.findall(r'(?:href="|\]\()([^"\s)]+)', text):
                u = urlsplit(href)
                with self.subTest(page=path.name, href=href):
                    if not u.netloc and not u.scheme:
                        if u.fragment:
                            # The sanitizer hall is the one sanctioned in-page jump:
                            # it must target our own authored anchor in the same file.
                            self.assertRegex(u.fragment, r'^gitedit-[a-z0-9-]+$')
                            self.assertIn(f'<a id="{u.fragment}"></a>', text)
                        if 'assets' in Path(u.path).parts:
                            # GitHub resolves a leading slash from the repository root.
                            base = ROOT if u.path.startswith('/') else path.parent
                            self.assertTrue((base / unquote(u.path).lstrip('/')).is_file())
                    elif u.netloc == 'github.com' and u.path.startswith('/overbaffe1/gitEdit') and (
                        u.path.rstrip('/') == '/overbaffe1/gitEdit' or u.path.lower().endswith('.md')
                    ):
                        # `:~:text=` is a text fragment — a browser search
                        # directive, not a reference to a heading or an id.
                        if not u.fragment.startswith(':~:text='):
                            self.assertFalse(u.fragment)

    def test_legacy_diagrams_stay_images_native_lab_is_explicit(self):
        # The user explicitly requested real native GitHub renderers. Permit them
        # only inside the new generated lab; keep the previous exhibits intact.
        main = README.read_text(encoding='utf-8')
        block = (SAMPLES / 'native_lab/readme-block.md').read_text(encoding='utf-8')
        self.assertEqual(main.count(block), 1)
        self.assertEqual(list(fence_languages(block)).count('mermaid'), 17)
        self.assertTrue({'stl', 'geojson', 'topojson'} <= set(fence_languages(block)))
        for path in DOCS:
            text = path.read_text(encoding='utf-8')
            if path == README:
                text = text.replace(block, '', 1)
            self.assertNotIn('mermaid', set(fence_languages(text)), path)
        legacy = main.replace(block, '', 1)
        self.assertFalse({'stl', 'geojson', 'topojson'} & set(fence_languages(legacy)))
        diagrams = re.findall(r'<a href="(assets/mermaid/[^\"]+)"><img src="([^\"]+)"[^>]+alt="([^\"]+)"', main)
        self.assertEqual(len({href for href, _, _ in diagrams}), 8)
        for href, src, alt in diagrams:
            self.assertEqual(src, href)
            self.assertTrue(alt.strip())
            self.assertEqual((ROOT / src).read_bytes()[:8], b'\x89PNG\r\n\x1a\n')
            self.assertIn(f'](atlas/samples/{Path(src).stem}.mmd)', main)
        self.assertEqual({p.stem for p in (ART / 'mermaid').glob('*.png')}, {p.stem for p in SAMPLES.glob('*.mmd')})

    def test_native_files_and_plates_regenerate_away_from_readme(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp)
            samples, assets = copy / 'atlas/samples', copy / 'assets'
            samples.mkdir(parents=True)
            assets.mkdir()
            (copy / 'README.md').write_text('untouched')
            for name in ('file_plates.py', 'weekly-skyline.py', 'snake-weeks.csv', 'crystal.stl', 'survey.geojson', 'sheets.topojson'):
                shutil.copy(SAMPLES / name, samples)
            subprocess.run([sys.executable, samples / 'weekly-skyline.py', '--update-readme'], check=True)
            subprocess.run([sys.executable, samples / 'file_plates.py'], check=True)
            self.assertEqual((copy / 'README.md').read_text(), 'untouched')
            for name in ('weekly-skyline.stl', 'crystal.stl', 'survey.geojson', 'sheets.topojson'):
                self.assertEqual((assets / name).read_bytes(), (SAMPLES / name).read_bytes())
            for plate in ('weekly-skyline', 'survey', 'sheets'):
                self.assertTrue((assets / f'{plate}.svg').is_file())
            for f in assets.iterdir():
                self.assertEqual(f.read_bytes(), (ART / f.name).read_bytes(), f.name)


class InteractiveSpaceFilesTest(unittest.TestCase):
    """Карта README и STL-каркас: свои пространства интерактива."""

    @staticmethod
    def _slug(heading):
        import unicodedata
        h = heading.strip().lower()
        h = ''.join(ch for ch in h if unicodedata.category(ch)[0] in ('L', 'N') or ch in '-_ ')
        return h.replace(' ', '-')

    def test_readme_map_is_live_svg(self):
        import xml.etree.ElementTree as ET
        svg = (ROOT / 'assets/readme-map.svg').read_text(encoding='utf-8')
        ET.fromstring(svg)
        self.assertEqual(svg.count('class="isle"'), 12)
        self.assertEqual(svg.count('gitEdit#'), 12)
        self.assertIn(':hover', svg)
        self.assertIn('<animate', svg)
        self.assertIn('target="_top"', svg)

    def test_map_slugs_match_headings(self):
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        heads = {self._slug(m.group(2)) for m in re.finditer(r'^(#{2,4}) (.+)$', readme, re.M)}
        svg = (ROOT / 'assets/readme-map.svg').read_text(encoding='utf-8')
        slugs = re.findall(r'gitEdit#([^" ]+)', svg)
        self.assertEqual(len(slugs), 12)
        for s in slugs:
            self.assertIn(s, heads, f'остров ведёт на несуществующий слаг: {s}')

    def test_poly_frame_stl_is_valid_ascii(self):
        stl = (ROOT / 'assets/poly-frame.stl').read_text(encoding='utf-8')
        self.assertTrue(stl.startswith('solid frame_poly'))
        self.assertTrue(stl.rstrip().endswith('endsolid frame_poly'))
        self.assertEqual(stl.count('facet normal'), 192)
        self.assertEqual(stl.count('facet normal'), stl.count('endfacet'))
        self.assertEqual(stl.count('vertex'), 192 * 3)

    def test_toggle_panel_target_switchboard(self):
        import xml.etree.ElementTree as ET
        svg = (ROOT / 'assets/toggle-panel.svg').read_text(encoding='utf-8')
        ET.fromstring(svg)
        self.assertEqual(svg.count('class="panel"'), 4)
        self.assertEqual(svg.count('href="#p'), 4)
        self.assertIn(':target', svg)
        self.assertIn('begin="play.click"', svg)
        self.assertIn('<style>', svg)

    def test_mouse_click_track_and_hovercards(self):
        import wave
        w = wave.open(str(ROOT / 'assets/mouse-clicks.wav'), 'rb')
        try:
            self.assertEqual(w.getnchannels(), 1)
            self.assertEqual(w.getframerate(), 22050)
            self.assertGreater(w.getnframes() / w.getframerate(), 5.0)
        finally:
            w.close()
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        self.assertIn('assets/mouse-clicks.wav', readme)
        self.assertIn('data-hovercard-url', readme)
        self.assertIn('@overbaffe1', readme)
        # настоящего аудио-тега нет — только упоминание в обратке; звук живёт в video
        self.assertNotIn('<audio controls', readme)

    def test_poly_frame_spin_flipbook(self):
        import xml.etree.ElementTree as ET
        svg = (ROOT / 'assets/poly-frame-spin.svg').read_text(encoding='utf-8')
        ET.fromstring(svg)
        self.assertEqual(svg.count('<g opacity="0">'), 16)
        self.assertEqual(svg.count('<animate'), 16)
        self.assertIn('#61419A', svg)
        self.assertIn('#EF6747', svg)
        for m in re.finditer(r'keyTimes="([^"]+)"', svg):
            kt = [float(x) for x in m.group(1).split(';')]
            self.assertTrue(all(b > a for a, b in zip(kt, kt[1:])), kt)
