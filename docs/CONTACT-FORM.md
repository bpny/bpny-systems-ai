# Contact delivery setup and acceptance gates

## Current state

Current sender: **BPNY Website <inquiries@bpnyconsulting.tech>**. Root-domain migration completed through PR #7, commit 2b1fca5a6d2b2cdf32e8619053e70b20195ec72e. Root Resend domain f08a49ee-9a1a-438b-9f52-03e061e51620 is verified, sending enabled, receiving and tracking disabled. The sensitive production key is sending-only and restricted to that root domain. Notification recipient remains info@bpnyitai.com; no receiving mailbox or root MX was created. The prior notify sender/domain and key were retained for rollback, not deleted.

Migration evidence: provider test 01a2473b-f23a-7bc4-8a47-051bf71a1984 and actual live website submission 01a2473e-8b45-75b0-9357-e013a0185c36 both read back as delivered from inquiries@bpnyconsulting.tech. Production dpl_8FpLidYc9SQHdCr42cnrEn4qiGYz is ready. All 32 local Node tests and 11 live Python checks pass. The owner confirmed successful delivery of the earlier subdomain setup; root-migration inbox placement was not independently inspected.

The public phone is owner-approved: 7165798965. Consultations have no fixed daily hours. Keep info@bpnyitai.com as recipient and direct email fallback.

Direct form submission is LIVE at https://www.bpnyconsulting.tech/#contact. Sender verification, sensitive credential installation, production function checks and the real browser submission test passed. Resend reports both labeled setup messages delivered. Inbox placement/visibility has not been independently inspected; owner confirmation is still useful. If configuration is deliberately disabled later, the browser retains the mailto fallback and labels it “Open email with these details.”

The owner approved Resend + Cloudflare Turnstile with no paid upgrades. Cloudflare connector was reauthorized (active account label cloudflare_mcp_curdy-sellie). A managed widget named BPNY website contact form was created and independently read back for bpnyconsulting.tech and www.bpnyconsulting.tech, with no clearance and no enterprise-only options. Public site key: 0x4AAAAAAGgu-D7SDmOUcrEJ. The server secret was transferred privately through the connector and installed as a sensitive production variable in Vercel; it was not printed into chat. A domain-scoped, sending-only Resend key was likewise captured privately and installed as sensitive. Public site-key configuration and CONTACT_FORM_ENABLED=true are non-sensitive production settings.

Resend's hosted connector response truncation has been bypassed with native OAuth MCP server `resend-direct` at https://mcp.resend.com/mcp, configured only in bpny-itai. The existing hosted connector is unchanged. OAuth succeeded; manage_connections enable attached native tools to the current conversation. A direct list-domains probe returned full domain names and IDs; native get-domain returned complete DNS records for notify.bpnyconsulting.tech (54af2b85-53f2-46b8-a979-4030708b7404). Domain status is verified and every supplied DKIM/SPF/CNAME record was read back as verified. Sending is enabled, receiving is disabled, and open/click tracking remain disabled. DNS changes were limited to sender subdomains in the Vercel-hosted zone, not existing mailbox MX records. The original hosted gateway issue is not patched. Do not recreate the domain.

## Architecture

- Native Vercel Node function: api/contact.js, with validation/delivery helpers in lib/contact.cjs.
- Public config endpoint: api/contact-config.js. Returns only availability and the public Turnstile site key; never API credentials.
- Browser progressive enhancement: assets/contact.js. Does not load Turnstile unless enabled configuration is returned. Success requires HTTP 202, ok:true and a nonempty provider reference.
- Build output is an allowlisted public/ tree built by node scripts/build_site.cjs. Backend code, tests, docs and credentials must not be served as static files.
- Tests use synthetic inputs and injected providers. tests/browser-fixture.cjs is local QA only, binds 127.0.0.1:4318 and never sends email. Its “LOCAL-QA-NOT-AN-EMAIL” reference is not a real provider receipt.

## Completed release evidence

- Source merged through PR #6: https://github.com/bpny/bpny-systems-ai/pull/6 ; commit f05f14208dcf4d09704306c89343ab6584c982c4.
- Production: dpl_8z3KB71JwieBQqtd2jhAcZmtiKmH, ready, serving the canonical host. Both native Vercel functions are bundled.
- Private Vercel preview checks confirmed configuration disabled, API GET 405, and backend/build source 404 before merge. CLI needed the correct local project link before its authenticated preview access worked.
- Initial Python urllib provider probe received non-JSON edge error 1010, not a Resend credential rejection. The production-equivalent Node fetch transport accepted the same idempotent test; do not diagnose this as missing permissions.
- Provider transport test: 01a244d3-8b5f-7166-abb3-41447dc7ab3a; Resend status delivered.
- Real browser form test: 01a244d6-10fa-7d08-bc95-322a66dcf005; real Turnstile verification and server request accepted; UI cleared fields and displayed the reference; Resend status delivered to info@bpnyitai.com. No customer information used.
- Production: all 11 Python site checks passed; malformed submission 400; foreign origin 403; private backend/scripts/tests/docs/environment paths 404; config available=true with public site key only.
- Local: all 32 Node contact/build tests passed. No analytics, booking or paid services were enabled.

## Provider setup gates (repeatable procedure)

1. Obtain owner approval for the email/spam-check providers and finish relevant sign-ins directly. Do not purchase upgrades or bypass Google sign-in restrictions.
2. In the intended existing Resend account, verify the intended sending domain. The current approved identity uses bpnyconsulting.tech; notify.bpnyconsulting.tech is retained as a historical rollback sender. Use exact DNS records supplied by Resend; do not replace the website's or existing Proton mailbox's MX records. Verify account domain status before claiming sender readiness.
3. Configure a sending-only, domain-scoped Resend key. Store it only as a sensitive Vercel environment variable. Do not place raw keys in chat, source, Git, documentation, or command output.
4. Create a Cloudflare Turnstile widget for www.bpnyconsulting.tech and bpnyconsulting.tech. Store the secret in Vercel; the site key is public. Use managed mode and action contact. Do not deploy official test keys as a production configuration.
5. Configure production variables: RESEND_API_KEY, TURNSTILE_SECRET_KEY, TURNSTILE_SITE_KEY. CONTACT_FORM_ENABLED must remain unset/false until the intended feature is ready; explicit true controls the public browser mode.
6. Confirm sender constant matches the verified domain (currently BPNY Website <inquiries@bpnyconsulting.tech>). Recipient is info@bpnyitai.com; visitors' addresses are reply-to only.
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
