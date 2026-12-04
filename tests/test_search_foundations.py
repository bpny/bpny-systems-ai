"""Run with python3 -m unittest discover -s tests -v.
Set BPNY_TEST_URL to exercise the same contract against a deployed site.
"""
import json
import os
from pathlib import Path
import unittest
from urllib.request import urlopen
from html.parser import HTMLParser
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = 'https://www.bpnyconsulting.tech/'


def read(path):
    base = os.environ.get('BPNY_TEST_URL')
    if base:
        request_path = '' if path == 'index.html' else path
        with urlopen(base.rstrip('/') + '/' + request_path, timeout=30) as response:
            assert response.status == 200
            return response.read().decode()
    return (ROOT / path).read_text()


class Document(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tags = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


class SearchFoundations(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = read('index.html')
        cls.doc = Document(cls.html)

    def test_brand(self):
        self.assertIn('<title>BPNY | IT &amp; AI Consulting in East Aurora, NY</title>', self.html)
        self.assertNotIn('BPNY Systems', self.html)
        self.assertIn('info@bpnyitai.com', self.html)

    def test_canonical(self):
        links = [a['href'] for t, a in self.doc.tags if t == 'link' and a.get('rel') == 'canonical']
        self.assertEqual(links, [CANONICAL])

    def test_sharing(self):
        meta = {a.get('property', a.get('name')): a.get('content') for t, a in self.doc.tags if t == 'meta'}
        self.assertEqual(meta['og:url'], CANONICAL)
        self.assertEqual(meta['og:site_name'], 'BPNY')
        self.assertTrue(meta['description'].startswith('BPNY '))
        self.assertNotIn('noindex', meta.get('robots', ''))

    def test_structured_data(self):
        raw = self.html.split('<script type="application/ld+json">')[1].split('</script>')[0]
        data = json.loads(raw)
        nodes = data['@graph']
        business = next(n for n in nodes if n['@type'] == 'ProfessionalService')
        self.assertEqual(business['name'], 'BPNY')
        self.assertEqual(business['url'], CANONICAL)
        self.assertEqual(business['email'], 'info@bpnyitai.com')
        self.assertEqual(business['address']['addressLocality'], 'East Aurora')
        self.assertTrue(any(n['@type'] == 'WebSite' and n['name'] == 'BPNY' for n in nodes))

    def test_sitemap(self):
        tree = ET.fromstring(read('sitemap.xml'))
        urls = [n.text for n in tree.findall('{*}url/{*}loc')]
        self.assertEqual(urls, [CANONICAL])

    def test_robots(self):
        robots = read('robots.txt')
        self.assertIn('User-agent: *', robots)
        self.assertIn('Allow: /', robots)
        self.assertIn('Sitemap: ' + CANONICAL + 'sitemap.xml', robots)
        self.assertNotIn('Disallow: /', robots)

    def test_content_and_assets(self):
        self.assertEqual(sum(t == 'h1' for t, _ in self.doc.tags), 1)
        self.assertIn('AI readiness &amp; workflow assessment', self.html)
        self.assertIn('Brandon Pierce', self.html)
        for path in ['styles.css', 'assets/site.js', 'assets/halftone.js', 'assets/logo/bpny-wordmark.svg']:
            self.assertTrue(read(path).strip())


if __name__ == '__main__':
    unittest.main()
