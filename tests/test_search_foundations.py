"""Run with python3 -m unittest discover -s tests -v.
Set BPNY_TEST_URL to exercise the same contract against a deployed site.
"""
import json
import os
from pathlib import Path
import unittest
from urllib.request import urlopen
from html.parser import HTMLParser
from functools import lru_cache
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = 'https://www.bpnyconsulting.tech/'
SERVICE_PATHS = ['services/fractional-it-consulting/', 'services/ai-readiness-assessment/', 'services/workflow-automation/']


@lru_cache(maxsize=None)
def read(path):
    base = os.environ.get('BPNY_TEST_URL')
    if base:
        request_path = '' if path == 'index.html' else path
        with urlopen(base.rstrip('/') + '/' + request_path, timeout=30) as response:
            assert response.status == 200
            return response.read().decode()
    local = ROOT / path
    return (local / 'index.html' if local.is_dir() else local).read_text()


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
        expected = [CANONICAL] + [CANONICAL + p for p in SERVICE_PATHS] + [CANONICAL + 'privacy/'] + [CANONICAL + p for p in ['case-studies/', 'case-studies/saas-consolidation/', 'case-studies/access-automation/', 'case-studies/ai-documentation/']]
        self.assertEqual(sorted(urls), sorted(expected))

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


    def test_professional_experience_attribution(self):
        self.assertIn('Brandon Pierce&rsquo;s professional experience', self.html)
        self.assertIn('not BPNY client results', self.html)
        self.assertIn('approximately 1,500 people', self.html)
        self.assertIn('Up to $3M', self.html)
        self.assertIn('Over $300K', self.html)
        self.assertIn('working directly with auditors', self.html)
        self.assertNotIn('annual vendor savings', self.html)
        self.assertNotIn('annual technology budgets', self.html)
        self.assertNotIn('data-count="725"', self.html)
        self.assertNotIn('data-count="50"', self.html)

    def test_privacy_notice(self):
        html = read('privacy/')
        self.assertIn('<h1', html)
        self.assertIn('Privacy', html)
        self.assertIn('info@bpnyitai.com', html)
        self.assertIn('href="/privacy/"', self.html)
        self.assertIn(CANONICAL + 'privacy/', read('sitemap.xml'))

    def test_public_phone(self):
        self.assertIn('href="tel:+17165798965"', self.html)
        for path in SERVICE_PATHS:
            self.assertIn('href="tel:+17165798965"', read(path))

    def test_service_pages(self):
        for path in SERVICE_PATHS:
            with self.subTest(path=path):
                html = read(path)
                doc = Document(html)
                self.assertEqual(sum(t == 'h1' for t, _ in doc.tags), 1)
                links = [a.get('href') for t, a in doc.tags if t == 'link' and a.get('rel') == 'canonical']
                self.assertEqual(links, [CANONICAL + path])
                self.assertIn('/' + path, self.html)
                self.assertIn('info@bpnyitai.com', html)
                self.assertIn('Brandon Pierce', html)
                data = json.loads(html.split('<script type="application/ld+json">')[1].split('</script>')[0])
                service = next(n for n in data['@graph'] if n['@type'] == 'Service')
                self.assertEqual(service['url'], CANONICAL + path)
                self.assertEqual(service['provider']['@id'], CANONICAL + '#business')
                for other in SERVICE_PATHS:
                    if other != path:
                        self.assertIn('/' + other, html)
                for tag, attrs in doc.tags:
                    for attr in ('src', 'href'):
                        value = attrs.get(attr, '')
                        if value.startswith('/') and not value.startswith('//'):
                            target = value.split('#')[0].split('?')[0].lstrip('/')
                            if target:
                                self.assertTrue(read(target).strip(), target)


if __name__ == '__main__':
    unittest.main()
