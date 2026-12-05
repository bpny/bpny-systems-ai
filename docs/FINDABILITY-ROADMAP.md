# BPNY findability roadmap

## Identity

- Public brand: BPNY (BPNY/ is the visual wordmark).
- Descriptor: IT & AI consulting.
- Canonical site: https://www.bpnyconsulting.tech/
- Based in East Aurora, NY; serving teams nationwide.
- Preserve info@bpnyitai.com until replacement email is configured and tested.
- Do not claim verified social profiles, client outcomes or certifications without evidence.

## Phase 1: domain and brand

- Domain attached to the existing Vercel project bpny-systems-ai in bpnys-projects.
- Root redirects to www; HTTPS now passed from the execution environment.
- Naming cleanup preserves the Paper & Ink visual design and current services.
- Redirect old web hosts to the new canonical host without changing mail DNS. The www.bpnyitai.com redirect is explicitly configured as a 308 in Vercel project-domain settings and verified by live request; bpnyitai.com currently takes its existing 307 hop to www first.
- Verified production release: PR #3, merge 058533608c904bd34fbb4a4d3ac67d59a0776b98, Vercel dpl_BMUekUveyttS5W7vsJ6xJ9hfDiZG. Seven live regression checks passed.

## Phase 2: search foundations

Implemented in source: canonical URL, metadata, WebSite and ProfessionalService JSON-LD, robots.txt, XML sitemap, legacy-host redirects, repeatable local/live tests.

Still requires account setup and/or decisions:

1. Google Search Console Domain ownership confirmed by the user after the supplied TXT record was added and verified through authoritative DNS, Cloudflare DNS and Google DNS. Keep the TXT record in place.
2. Sitemap submitted in Search Console and read back as Success, with four discovered pages at submission. Homepage inspection reports Page is indexed. Indexing requests for all three service pages were accepted into the crawl queue; exact readbacks are stored in docs/SEARCH-SETUP.json. Submission and crawl-queue acceptance are not indexing guarantees.
3. Verify Bing Webmaster Tools, optionally importing an authorized Search Console property.
4. Direct inquiry delivery, click-to-call and a privacy notice are deployed. The live form passed real Turnstile/server validation and Resend reports the labeled test delivered. Do not count acceptance or a call click as a confirmed sales lead. Analytics/provider selection remains pending; no tracking was added.
5. Confirm official LinkedIn and other profile URLs before adding sameAs references.

## Phase 3: service pages

Implemented topics, not validated search-volume claims:
- `/services/fractional-it-consulting/` — lead offer on the homepage.
- `/services/ai-readiness-assessment/`
- `/services/workflow-automation/`

Each page explains audience, scope, potential deliverables, preparation, boundaries, FAQs and an email CTA; it links to the other services and founder bio. No invented prices, customer outcomes or support guarantees. Source: `scripts/build_service_pages.py`; generated HTML is committed, requires no deployment build and is fully readable without JavaScript. Sitemap contains the homepage and all three service URLs. Local/live regression checks cover metadata, linked assets, service schema, sitemap membership and discovery from homepage.

## Phase 4: evidence

User-confirmed professional background: currently manages IT innovation and AI at an organization of approximately 1,500 people; managed budgets up to $3M; delivered over $300K in savings. Neither budget period nor savings period was specified, so do not label these annual. SOC 2, PCI and SOX involvement includes managing controls, evidence creation and collection, audit support and management, and direct work with auditors. Attribute these to Brandon's professional experience, not BPNY client outcomes or BPNY-held certifications. LinkedIn is deferred at the user's request.

Owner-confirmed case studies now have a `/case-studies/` overview and three detail pages: SaaS consolidation ($160,000 annual recurring savings), access automation (more than 1,200 annual requests without manual IT handling, approvals retained), and AI-assisted documentation (selected internal Slack channels → Zapier → owner-only Notion drafts → human review/publication). These are selected professional experience, not BPNY client engagements or independently audited results. Source of truth: `scripts/build_case_studies.py`; claim boundaries: `docs/CASE-STUDIES.md`. Homepage previews, contextual service links and sitemap entries make them discoverable. Publication/indexing verification remains distinct.

Remaining: photo permission and any permission-based testimonials. Label demonstrations as demonstrations.

## Phase 5: distribution

Align personal LinkedIn/company profiles and relevant local relationships. Determine Google Business Profile eligibility based on actual in-person client contact; online-only businesses are not eligible. Avoid mass directories, fabricated reviews and near-duplicate location pages.

## Verification

Local: python3 -m unittest discover -s tests -v
Live: BPNY_TEST_URL=https://www.bpnyconsulting.tech python3 -m unittest discover -s tests -v

Also inspect root/legacy redirects, assets, mobile layout and navigation in a browser. No real contact submission or email send is part of smoke testing.
