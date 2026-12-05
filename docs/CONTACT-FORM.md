# Contact delivery setup and acceptance gates

## Current state

The public phone is owner-approved: 7165798965. Consultations have no fixed daily hours. Keep info@bpnyitai.com as recipient and direct email fallback.

Direct form submission is deliberately OFF until sender verification, spam-check setup and a real delivery test are complete. With configuration absent, the browser retains the existing mailto form and accurately labels the button “Open email with these details.” Do not claim that this sends or delivers an inquiry.

The owner approved Resend + Cloudflare Turnstile with no paid upgrades. Cloudflare connector was reauthorized (active account label cloudflare_mcp_curdy-sellie). A managed widget named BPNY website contact form was created and independently read back for bpnyconsulting.tech and www.bpnyconsulting.tech, with no clearance and no enterprise-only options. Public site key: 0x4AAAAAAGgu-D7SDmOUcrEJ. Secret was deliberately omitted from connector output and has not yet been installed in Vercel.

Resend's hosted connector response truncation has been bypassed with native OAuth MCP server `resend-direct` at https://mcp.resend.com/mcp, configured only in bpny-itai. The existing hosted connector is unchanged. OAuth succeeded; manage_connections enable attached native tools to the current conversation. A direct list-domains probe returned full domain names and IDs; native get-domain returned complete DNS records for notify.bpnyconsulting.tech (54af2b85-53f2-46b8-a979-4030708b7404). Domain status is not_started; sending enabled, receiving disabled, open and click tracking disabled. The original hosted gateway issue is not patched. Do not recreate the domain. Sender DNS verification, scoped key installation and a real email test remain pending; no email test has been sent.

## Architecture

- Native Vercel Node function: api/contact.js, with validation/delivery helpers in lib/contact.cjs.
- Public config endpoint: api/contact-config.js. Returns only availability and the public Turnstile site key; never API credentials.
- Browser progressive enhancement: assets/contact.js. Does not load Turnstile unless enabled configuration is returned. Success requires HTTP 202, ok:true and a nonempty provider reference.
- Build output is an allowlisted public/ tree built by node scripts/build_site.cjs. Backend code, tests, docs and credentials must not be served as static files.
- Tests use synthetic inputs and injected providers. tests/browser-fixture.cjs is local QA only, binds 127.0.0.1:4318 and never sends email. Its “LOCAL-QA-NOT-AN-EMAIL” reference is not a real provider receipt.

## Provider setup gates

1. Obtain owner approval for the email/spam-check providers and finish relevant sign-ins directly. Do not purchase upgrades or bypass Google sign-in restrictions.
2. In the intended existing Resend account, verify a sending subdomain, preferably notify.bpnyconsulting.tech. Use exact DNS records supplied by Resend; do not replace the website's or existing Proton mailbox's MX records. Verify account domain status before claiming sender readiness.
3. Configure a sending-only, domain-scoped Resend key. Store it only as a sensitive Vercel environment variable. Do not place raw keys in chat, source, Git, documentation, or command output.
4. Create a Cloudflare Turnstile widget for www.bpnyconsulting.tech and bpnyconsulting.tech. Store the secret in Vercel; the site key is public. Use managed mode and action contact. Do not deploy official test keys as a production configuration.
5. Configure production variables: RESEND_API_KEY, TURNSTILE_SECRET_KEY, TURNSTILE_SITE_KEY. CONTACT_FORM_ENABLED must remain unset/false until the intended feature is ready; explicit true controls the public browser mode.
6. Confirm sender constant matches the verified domain (currently planned: BPNY Website <inquiries@notify.bpnyconsulting.tech>). Recipient is info@bpnyitai.com; visitors' addresses are reply-to only.
7. Deploy with configuration, submit ONE clearly labeled synthetic delivery test through the real form, capture actual provider receipt and read provider email status. Confirm actual receipt in the inbox separately, via owner confirmation if inbox access is unavailable.
8. Re-test error handling and disabled configuration without sending repeated live emails. Never label provider acceptance as inbox delivery.

## Verification commands

```sh
python3 scripts/build_service_pages.py
node scripts/build_site.cjs
python3 -m unittest discover -s tests -v
node --test tests/*.test.cjs
BPNY_TEST_URL=https://www.bpnyconsulting.tech python3 -m unittest discover -s tests -v
```

Post-release: verify canonical pages, phone hrefs, privacy page, sitemap, config state, unsupported API methods, and 404 for /lib/, /scripts/, /tests/ and /docs/ paths. Do not expose QA fixtures or credentials. Until provider gates complete, report the server-backed form and real inbox delivery as PENDING, not complete.
