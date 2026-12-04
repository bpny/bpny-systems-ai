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

Implemented in source: canonical URL, metadata, WebSite and ProfessionalService JSON-LD, robots.txt, one-page XML sitemap, legacy-host redirects, repeatable local/live tests.

Still requires account setup and/or decisions:

1. Verify bpnyconsulting.tech as a Domain property in Google Search Console. Google supplies a unique DNS TXT verification value; never invent one. Verify before claiming ownership success.
2. Submit https://www.bpnyconsulting.tech/sitemap.xml and inspect the homepage. Submission is not a guarantee of indexing.
3. Verify Bing Webmaster Tools, optionally importing an authorized Search Console property.
4. Choose a measurement provider and privacy approach before adding tracking. The existing mailto form does not prove a delivered inquiry; distinguish intent clicks from actual leads.
5. Confirm official LinkedIn and other profile URLs before adding sameAs references.

## Phase 3: service pages

Initial topics, not validated search-volume claims:
- AI readiness and workflow assessment.
- Fractional IT consulting.
- Workflow and onboarding automation.

For each, confirm scope, audience, deliverables, engagement process and CTA. No invented prices or guarantees. Link pages from homepage and include in sitemap when published.

## Phase 4: evidence

Confirm biography, photo permission, professional profile URL, and context for existing experience statistics. Separate prior employment experience from BPNY client results. Use only permission-based testimonials. Label demonstrations as demonstrations.

## Phase 5: distribution

Align personal LinkedIn/company profiles and relevant local relationships. Determine Google Business Profile eligibility based on actual in-person client contact; online-only businesses are not eligible. Avoid mass directories, fabricated reviews and near-duplicate location pages.

## Verification

Local: python3 -m unittest discover -s tests -v
Live: BPNY_TEST_URL=https://www.bpnyconsulting.tech python3 -m unittest discover -s tests -v

Also inspect root/legacy redirects, assets, mobile layout and navigation in a browser. No real contact submission or email send is part of smoke testing.
