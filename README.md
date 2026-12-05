# BPNY

IT & AI consulting for small businesses, founders and growing teams. Based in East Aurora, NY; serving clients nationwide.

Production: https://www.bpnyconsulting.tech/

Static HTML, CSS and JavaScript with native Vercel Node endpoints. `node scripts/build_site.cjs` copies an allowlist of public files into `public/`; backend code and documentation are not served statically. Preserve the Paper & Ink identity and info@bpnyitai.com contact address.

Service-page copy and markup are maintained in `scripts/build_service_pages.py`. Run `python3 scripts/build_service_pages.py` after edits and commit the generated `services/*/index.html` files and `sitemap.xml`. The generator and development files are excluded from the public output. Direct contact submission stays disabled until email and spam-check configuration is verified; see [contact setup](docs/CONTACT-FORM.md).

## Checks

```sh
node scripts/build_site.cjs
node --test tests/*.test.cjs
python3 -m unittest discover -s tests -v
BPNY_TEST_URL=https://www.bpnyconsulting.tech python3 -m unittest discover -s tests -v
```

See [the findability roadmap](docs/FINDABILITY-ROADMAP.md) for remaining account verification, content and measurement work.

