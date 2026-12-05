# Case-study editorial contract

Source: Brandon Pierce's firsthand account and explicit publication authorization in the case-study interview. These are owner-confirmed professional-experience narratives, not independent financial/audit verification and not BPNY client engagements. No employer names, screenshots, confidential source documents or testimonials are used.

## Confirmed facts and boundaries

### SaaS consolidation
- SaaS technology organization, 750+ users; consolidation completed over six months.
- Evaluated org-wide tooling overlap, involved stakeholders in process change, built Atlassian tooling/workflows/integrations, migrated users, established onboarding procedures and documentation.
- Retired Asana, Guru and Trello annual renewing contracts: combined $100,000 annual recurring savings. Renegotiated Atlassian: $60,000 annual recurring savings. Total $160,000 annual recurring, NOT six-month realized cash savings or an independently audited figure.
- Ad hoc Asana project management outside development became shared Atlassian workflows, cross-team assignment, standardized reporting and high-level planning. Faster onboarding and improved user experience are qualitative observations.
- Future cost avoidance unquantified. Do not claim this initiative accounts for the career-wide $300K+ savings total.

### Access automation
- Approximately 800 users; no implementation timeline or selected vendor supplied.
- Compared multiple tools using POCs against current workflow/compliance needs, feature fit, ease of use and cost.
- Old Jira forms required IT review and manual manager/app-owner lookup from maintained lists, routing approvals and assignment for provisioning.
- New standard supported request path uses role/app rules for manager approval when required, HRIS manager lookup, Slack manager approve/deny, tool-managed app-owner approval via Slack, integrated provisioning.
- Owner explicitly confirmed MORE THAN 1,200 access requests annually no longer required manual IT handling; managers and application owners still approved. Do not say tickets/requests were eliminated, approvals bypassed, all access was touchless, or invent hours saved.
- Wider implementation covers onboarding, ad hoc access and offboarding; quantified metric applies only to supported access requests. Logs capture approver, grant time and access level in system of record. No certification, perfect reliability or universal integration claims.
- Experience with Lumos, Torii, Serval, Okta, Jira Service Management, Cisco Duo and others is broader background, not evidence any particular one was selected here.

### AI-assisted documentation
- Similar loops implemented across multiple organizations; showcase ONE Slack/Zapier/Notion example without implying all organizations shared that stack.
- Selected Slack channels were internally public (available to all org users), not public internet channels or blanket Slack monitoring. Selected because process changes were discussed there. Do not invent sensitive-data filtering or broader source safeguards.
- AI via Zapier identifies new/updated documentation needs, drafts in Notion, labels AI-generated/pending review, identifies likely owner from context, alerts via Slack.
- Draft changes visible only to document owners until owner review and publication. Pending AI caveat removed after review; do not imply provenance logs erased or an undocumented retention policy.
- Concrete incident: recent process release rolled back; automation found process doc, drafted rollback update and alerted owner for approval. Do not assert automatically published rollback.
- Owner confirmed useful expert-approved drafts, previously undocumented procedures becoming available and people using resulting guidance. Qualitative only; no measured time/accuracy/adoption rate.
- Review remains human work. Do not promise zero workload, continuously correct docs, complete coverage, or equate a document collection with a formal context graph.

## Release contract

Generate with `python3 scripts/build_case_studies.py` and `python3 scripts/build_service_pages.py`. Publish overview plus three detail pages, with homepage navigation/preview and contextual links from all three services. Case pages retain professional-experience attribution, inquiry links, crosslinks, unique metadata, canonical URLs, breadcrumbs and structured data. Public build allowlist must include case-studies but exclude source, tests, docs and secrets.

Run both Python and Node regressions; inspect desktop and narrow mobile layouts and primary navigation; after release rerun Python suite against the canonical production hostname. Accessible pages/sitemap do not prove search indexing or business results.
