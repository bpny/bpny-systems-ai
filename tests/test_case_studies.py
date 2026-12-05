"""Case-study publishing contract; also runs against BPNY_TEST_URL."""
import json
import re
import unittest
from html import unescape
from test_search_foundations import read, Document, CANONICAL

PATHS = ['case-studies/', 'case-studies/saas-consolidation/',
         'case-studies/access-automation/', 'case-studies/ai-documentation/']
SERVICE_CASES = {
    'services/fractional-it-consulting/': PATHS[1],
    'services/workflow-automation/': PATHS[2],
    'services/ai-readiness-assessment/': PATHS[3],
}


def text(html):
    return ' '.join(unescape(re.sub('<[^>]+>', ' ', html)).split())


class CaseStudies(unittest.TestCase):
    def test_homepage_discovery(self):
        html = read('index.html')
        self.assertIn('href="/case-studies/"', html)
        for path in PATHS[1:]:
            self.assertIn('href="/' + path + '"', html)
        self.assertIn('not BPNY client', text(html))

    def test_service_contextual_discovery(self):
        for service, case in SERVICE_CASES.items():
            with self.subTest(service=service):
                self.assertIn('href="/' + case + '"', read(service))
                self.assertIn('href="/case-studies/"', read(service))

    def test_metadata_attribution_and_links(self):
        titles = []
        for path in PATHS:
            with self.subTest(path=path):
                html = read(path)
                doc = Document(html)
                self.assertEqual(sum(t == 'h1' for t, _ in doc.tags), 1)
                canonical = [a.get('href') for t, a in doc.tags if t == 'link' and a.get('rel') == 'canonical']
                self.assertEqual(canonical, [CANONICAL + path])
                meta = {a.get('property', a.get('name')): a.get('content') for t, a in doc.tags if t == 'meta'}
                self.assertEqual(meta['og:url'], CANONICAL + path)
                self.assertTrue(meta['description'])
                self.assertNotIn('noindex', meta.get('robots', ''))
                titles += re.findall(r'<title>(.*?)</title>', html)
                visible = text(html)
                self.assertIn('Brandon Pierce', visible)
                self.assertIn('not BPNY client', visible)
                self.assertIn('professional experience', visible.lower())
                self.assertIn('href="/#contact"', html)
                for tag, attrs in doc.tags:
                    for attr in ('src', 'href'):
                        value = attrs.get(attr, '')
                        if value.startswith('/') and not value.startswith('//'):
                            target = value.split('#')[0].split('?')[0].lstrip('/')
                            if target:
                                self.assertTrue(read(target).strip(), target)
        self.assertEqual(len(titles), len(PATHS))
        self.assertEqual(len(set(titles)), len(PATHS))

    def test_schema(self):
        for path in PATHS:
            html = read(path)
            blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
            nodes = []
            for block in blocks:
                data = json.loads(block)
                nodes.extend(data.get('@graph', [data]))
            self.assertTrue(any(n['@type'] == 'BreadcrumbList' for n in nodes))
            if path == PATHS[0]:
                self.assertTrue(any(n['@type'] == 'CollectionPage' for n in nodes))
            else:
                article = next(n for n in nodes if n['@type'] == 'Article')
                self.assertEqual(article['author']['name'], 'Brandon Pierce')
                self.assertEqual(article['url'], CANONICAL + path)

    def test_confirmed_claim_boundaries(self):
        savings = text(read(PATHS[1]))
        for claim in ['$160,000', '$100,000', '$60,000', 'Asana', 'Guru', 'Trello', 'Atlassian', '750']:
            self.assertIn(claim, savings)
        self.assertIn('annual', savings.lower())
        access = text(read(PATHS[2]))
        for claim in ['1,200', '800', 'HRIS', 'Slack']:
            self.assertIn(claim, access)
        self.assertIn('manual IT handling', access)
        self.assertIn('approval', access)
        docs = text(read(PATHS[3]))
        for claim in ['Slack', 'Zapier', 'Notion', 'rollback', 'review']:
            self.assertIn(claim, docs)
        self.assertNotIn('without human workload', docs)
        self.assertNotIn('always up to date', docs)


if __name__ == '__main__':
    unittest.main()
