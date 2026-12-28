"""Offline checks for the v0.15 generator and the distributable scene."""
import ast
import hashlib
import json
import math
from pathlib import Path
import re
import unittest
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / 'model'
SCENE = MODEL / 'scene' / '红岭中学-v0.15.blend'


def read(path):
    return path.read_text(encoding='utf-8-sig')


class ModelTests(unittest.TestCase):
    def test_dependency_closure(self):
        pending = ['assemble', 'validate']
        seen = set()
        while pending:
            name = pending.pop()
            if name in seen:
                continue
            seen.add(name)
            path = MODEL / (name + '.py')
            tree = ast.parse(read(path), filename=path.name)
            for node in ast.walk(tree):
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == 'runfile':
                    dep = ast.literal_eval(node.args[0])
                    self.assertRegex(dep, r'^[a-z0-9_]+$')
                    pending.append(dep)
                if isinstance(node, ast.Constant) and isinstance(node.value, str) and node.value.endswith('.json'):
                    self.assertTrue((MODEL / node.value).is_file(), node.value)
        self.assertEqual(seen, {f.stem for f in MODEL.glob('*.py')})

    def test_photo_cameras(self):
        presets = json.loads(read(MODEL / 'lens15.json'))
        self.assertEqual(set(presets), set('Steps Seats Stage Curve Roof Mesh Dusk Wide Loge'.split()))
        for name, cam in presets.items():
            with self.subTest(camera=name):
                self.assertGreater(cam['lens'][0], 0)
                self.assertGreater(cam['clip'], 0)
                w, h = cam['size']
                x, y = cam['out']
                self.assertGreater(min(w, h, x, y), 0)
                self.assertAlmostEqual(w / h, x / y, delta=.002)
                axes = cam['orientation']
                self.assertEqual(len(axes), 3)
                for i, v in enumerate(axes):
                    self.assertEqual(len(v), 3)
                    self.assertTrue(all(math.isfinite(n) for n in v))
                    for j, u in enumerate(axes):
                        self.assertAlmostEqual(sum(a * b for a, b in zip(v, u)), int(i == j), delta=.0001)
        self.assertIn("record('Stand'", read(MODEL / 'shoot15.py'))
        self.assertIn("record('BridgeText'", read(MODEL / 'shoot15.py'))

    def test_visible_lettering_and_gaps(self):
        text = json.loads(read(MODEL / 'inscriptions.json'))
        self.assertEqual(set(text), {'motto', 'qiwu', 'gym', 'apart', 'courts', 'stand', 'bridge'})
        self.assertEqual(text['courts'], ['B2'])
        self.assertEqual(text['gym'], '健身馆')
        # An omitted glyph still occupies one position. Do not strip trailing blanks.
        self.assertEqual(text['bridge'], {
            '13-上': '心怀热爱奔赴山海青春作伴逐梦' + ' ' * 2,
            '13-下': '心怀热爱奔赴山海青春作伴逐梦' + ' ' * 2,
            '08': '心怀热爱奔赴山海青春作伴逐梦' + ' ' * 2,
            '05': '心怀热爱奔赴山海青春作伴' + ' ' * 4,
            '03': '心怀热' + ' ' * 13,
        })
        self.assertEqual(text['stand'], {
            'left': '发展体育运动',
            'right': '增强人民体' + ' ',
            'bannerL': ' ' * 4 + '承远志为国育才红岭俊彦奏弦歌不辍  心砥砺',
            'bannerR': '健  长空凌云筑梦集团锐师闯赛场无畏凭实' + ' ' * 5,
        })

    def test_native_file_integrity(self):
        raw = SCENE.read_bytes()
        self.assertEqual(raw[:4], bytes.fromhex('28b52ffd'))
        expected, filename = read(SCENE.with_suffix('.blend.sha256')).strip().split(maxsplit=1)
        self.assertEqual(filename, SCENE.name)
        self.assertEqual(hashlib.sha256(raw).hexdigest(), expected)
        for name in ('badge15.py', 'validate.py', 'inputs.py'):
            self.assertIn('1c035eef75f944b72c0725b9eca85a8393cce14cd2bc6b51b2aed89c8bae9ec3', read(MODEL / name))

    def test_public_files_and_links(self):
        for page in [ROOT / 'README.md', ROOT / 'docs/README.en.md', MODEL / 'README.md', ROOT / 'CONTRIBUTING.md']:
            for link in re.findall(r'\]\(([^)]+)\)', read(page)):
                if link.startswith(('https://', '#')):
                    continue
                dest = (page.parent / unquote(link.split('#')[0])).resolve()
                self.assertIn(ROOT, dest.parents)
                self.assertTrue(dest.exists(), (page, link))
        images = list((ROOT / 'docs/images').glob('*.jpg'))
        self.assertGreaterEqual(len(images), 16)
        for file in images:
            raw = file.read_bytes()
            self.assertTrue(raw.startswith(b'\xff\xd8') and raw.endswith(b'\xff\xd9'))
            self.assertNotIn(b'Exif\0\0', raw)
        for path in [*MODEL.glob('*.py'), *MODEL.glob('*.json')]:
            self.assertNotRegex(read(path), r'(?i)(?:[A-Z]:[\\/](?:users|documents)[\\/]|/home/|/Users/|github_pat_|wxid_)')


if __name__ == '__main__':
    unittest.main(verbosity=2)
