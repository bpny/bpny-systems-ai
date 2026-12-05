# BPNY

IT & AI consulting for small businesses, founders and growing teams. Based in East Aurora, NY; serving clients nationwide.

Production: https://www.bpnyconsulting.tech/

Static HTML, CSS and JavaScript with native Vercel Node endpoints. `node scripts/build_site.cjs` copies an allowlist of public files into `public/`; backend code and documentation are not served statically. Preserve the Paper & Ink identity and info@bpnyitai.com contact address.

Service-page copy and markup are maintained in `scripts/build_service_pages.py`. Run `python3 scripts/build_service_pages.py` after edits and commit the generated `services/*/index.html` files and `sitemap.xml`. The generator and development files are excluded from the public output. Direct contact submission stays disabled until email and spam-check configuration is verified; see [contact setup](docs/CONTACT-FORM.md).

## Case studies

Case-study copy, metadata and shared markup are maintained in `scripts/build_case_studies.py`. Run `python3 scripts/build_case_studies.py` after edits and commit the generated `case-studies/**/index.html` files. Styling is in `assets/case-studies.css`; the homepage preview uses `styles.css`. The service generator owns contextual service links and the sitemap, including all four case-study URLs. Regenerate both sets of pages before release:

```sh
python3 scripts/build_case_studies.py
python3 scripts/build_service_pages.py
```

These stories are owner-confirmed accounts of Brandon Pierce's professional experience, not BPNY client engagements or independently audited results. Preserve annual recurring savings periods, the access-request metric's manual-IT-handling scope, required approvals, and AI owner-review/source-channel boundaries. See `docs/CASE-STUDIES.md` for the editorial evidence contract.

## Verification commands

```sh
node scripts/build_site.cjs
node --test tests/*.test.cjs
python3 -m unittest discover -s tests -v
BPNY_TEST_URL=https://www.bpnyconsulting.tech python3 -m unittest discover -s tests -v
```

See [the findability roadmap](docs/FINDABILITY-ROADMAP.md) for remaining account verification, content and measurement work.

