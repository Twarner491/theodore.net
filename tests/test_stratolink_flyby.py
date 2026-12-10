"""The field atlas, its SVG sampler and the tiny link have to agree."""
import re
import struct
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
PAGE = (ROOT / 'docs/index.md').read_text()
SVG = ET.fromstring(re.search(r'<svg\b.*?</svg>', PAGE[PAGE.index('<div class="projscale">'):], re.S)[0])
NS = {'s': 'http://www.w3.org/2000/svg'}


class StratolinkFlybyTest(unittest.TestCase):
    def test_each_animation_step_samples_exactly_one_complete_pose(self):
        filt = SVG.find(".//s:filter[@id='tow-wind']", NS)
        field = filt.find('s:feImage', NS)
        file = ROOT / 'docs' / field.attrib['href'].lstrip('/')
        with file.open('rb') as handle:
            header = handle.read(24)
        self.assertEqual(header[:8], b'\x89PNG\r\n\x1a\n')
        width, height = struct.unpack('>II', header[16:24])
        step = int(filt.attrib['height'])
        atlas = int(field.attrib['height'])
        self.assertEqual(width * atlas, height * int(field.attrib['width']))
        self.assertEqual(atlas % step, 0)
        animation = field.find('s:animate', NS)
        self.assertEqual(animation.attrib['calcMode'], 'discrete')
        self.assertEqual(list(map(int, animation.attrib['values'].split(';'))), list(range(0, -atlas, -step)))

    def test_both_prints_keep_clear_sky_around_the_entire_cloth(self):
        photo = SVG.find(".//s:image[@class='flyby-cloth']", NS)
        window = SVG.find(".//s:clipPath[@id='tow-banner-side']/s:rect", NS)
        with Image.open(ROOT / 'docs' / photo.attrib['href'].lstrip('/')) as texture:
            alpha = texture.getchannel('A')
        scale = alpha.height / int(photo.attrib['height'])
        face_width = round(scale * int(window.attrib['width']))
        self.assertEqual((alpha.width, alpha.height), (face_width * 2, round(scale * int(window.attrib['height']))))
        for start in (0, face_width):
            face = alpha.crop((start, 0, start + face_width, alpha.height))
            self.assertEqual(face.getextrema(), (0, 255))
            left, top, right, bottom = face.getbbox()
            self.assertGreaterEqual(min(left, top, face_width - right, alpha.height - bottom), 4)
        final = SVG.find(".//s:filter[@id='tow-wind']", NS)[-1]
        self.assertEqual((final.attrib['operator'], final.attrib['in2']), ('atop', 'cloth'))

    def test_only_visible_airframe_silhouettes_and_blades_accept_pointer_input(self):
        card = SVG.find(".//s:g[@id='image-card-3']", NS)
        layer = card.find("s:g[@clip-path='url(#stratolink-sky)']", NS)
        self.assertEqual(layer.attrib.get('pointer-events'), 'none')
        link = layer.find('.//s:a', NS)
        self.assertEqual((link.attrib['href'], link.attrib['target']), ('https://boob.horse/', '_blank'))
        hits = [node for node in layer.iter() if node.attrib.get('pointer-events') not in (None, 'none')]
        self.assertEqual(len(hits), 4)
        self.assertTrue(all(node in set(link.iter()) for node in hits))
        self.assertCountEqual([(node.attrib['href'], node.attrib['pointer-events']) for node in hits],
                              [('#tow-plane-shape', 'visibleFill'), ('#tow-bank-shape', 'visibleFill'),
                               ('#tow-propeller', 'visiblePainted'), ('#tow-propeller', 'visiblePainted')])
        for node in hits:
            self.assertIsNotNone(SVG.find(".//*[@id='%s']" % node.attrib['href'][1:]))
