"""Regenerate the committed, dependency-free service pages and sitemap.
Run from any directory: python3 scripts/build_service_pages.py
"""
import json
from html import escape as e
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://www.bpnyconsulting.tech/'
PAGES = [
    {
        'slug': 'fractional-it-consulting',
        'name': 'Fractional IT Consulting',
        'title': 'Fractional IT Consulting for Small Businesses | BPNY',
        'description': 'Senior IT guidance without a full-time hire. BPNY helps growing teams organize SaaS, access, vendors and technology priorities. East Aurora, NY. Nationwide.',
        'deck': 'A clear owner for the technology decisions that keep landing on your desk.',
        'intro': 'Fractional IT consulting gives your business access to senior IT judgment on a scoped, part-time basis. BPNY helps small businesses and growing teams make practical decisions about their apps, access, vendors and next steps—without starting with a full-time leadership hire.',
        'sections': [
            ('When the founder has become the IT department', [
                'The warning signs are usually ordinary: a renewal nobody owns, an employee waiting for access, an app bill that keeps growing, or a vendor proposal you cannot confidently evaluate. Each issue is manageable on its own. Together, they pull time away from running the business.',
                'This service is for owners, operations leads and lean internal teams that need someone to connect those issues and help decide what to fix first. It can also support an existing IT provider by giving the business a clearer plan, defined responsibilities and a counterpart for technology decisions.'
            ], []),
            ('What we can work on', [
                'The scope starts with your business, not a new stack of tools. Depending on what is getting in the way, the work can include:'
            ], [
                'SaaS ownership: which applications you have, who uses them, what they cost and when they renew.',
                'Identity and access: how people join, change roles and leave, including approvals and account ownership.',
                'Vendor decisions: comparing proposals, documenting requirements and identifying overlapping products.',
                'Technology priorities: separating urgent problems from longer-term improvements and assigning owners.',
                'Operational documentation: making recurring tasks and responsibilities understandable to the people doing the work.',
                'AI decisions: identifying where better documentation or a simple workflow should come before an AI purchase.'
            ]),
            ('What you should leave with', [
                'We agree on the deliverables before work begins. Useful starting outputs can include an application and owner inventory, a short risk-and-priority register, a vendor renewal view, or a practical roadmap with next actions. The point is to make the next decision easier, not to leave you with a report nobody uses.',
                'Where implementation is included, we define the changes, approvals and handoff. Where another provider needs to do the work, the plan should make that responsibility explicit. Your business should retain ownership of its accounts, documentation and decisions.'
            ], []),
            ('Start with the decisions you are already facing', [
                'Bring a current issue: an upcoming renewal, inconsistent onboarding, a tool migration or uncertainty about who owns IT. We start by understanding the team, systems and constraints. From there, we agree on a bounded first engagement and whether project work or ongoing guidance makes more sense.',
                'For discovery, an app list, a rough picture of the team and a few examples of recurring problems are helpful. They do not need to be polished. Do not send passwords, recovery codes or sensitive records in an introductory email.'
            ], []),
            ('What this service is—and is not', [
                'Fractional guidance is not automatically an outsourced help desk or a round-the-clock incident response contract. Support hours, system administration, implementation and response expectations need to be agreed explicitly. If you need day-to-day device support, we can discuss how advisory work would fit alongside the provider responsible for it.',
                'BPNY is led by Brandon Pierce in East Aurora, New York. His background spans enterprise IT operations, identity and access automation, SaaS administration and vendor negotiations. The approach applies that experience to smaller teams; it is not a claim that every engagement needs enterprise-scale tooling.'
            ], [])
        ],
        'faqs': [
            ('Do we need an internal IT team?', 'No. The starting point can be an owner or operations lead who is currently making technology decisions. If you already have internal IT or an external support provider, we can define a complementary scope rather than duplicate their work.'),
            ('Is this the same as hiring a managed service provider?', 'Not necessarily. The focus here is ownership, priorities and decision-making. A managed service provider may handle routine support and monitoring. The exact division of work should be agreed before either engagement starts.'),
            ('Can we start with one problem instead of an ongoing retainer?', 'Yes. We can discuss a focused assessment or project first. Duration, fees and any ongoing involvement are scoped around the actual work, not assumed from a package on this page.')
        ]
    },
    {
        'slug': 'ai-readiness-assessment',
        'name': 'AI Readiness & Workflow Assessment',
        'title': 'AI Readiness Assessment for Small Businesses | BPNY',
        'description': 'Find useful AI opportunities before buying more tools. BPNY assesses workflows, data risks and practical next steps for small businesses and growing teams.',
        'deck': 'Find the useful AI project. Skip the expensive experiment.',
        'intro': 'An AI readiness assessment looks at how your team works, what information it uses and where AI could help—or create more risk than value. BPNY helps small businesses and growing teams choose a sensible starting point before committing to another subscription or a broad rollout.',
        'sections': [
            ('Start with a recurring task, not a tool demo', [
                'A convincing demo is not the same as a useful business workflow. Drafting an internal summary, finding an approved procedure and making a customer-facing decision have very different review requirements. A tool that works well for one may be inappropriate for another.',
                'This assessment is useful when people are already trying AI without shared guidance, leadership wants a practical plan, or a team has an idea but is unsure about data access, accuracy or ownership. We look for a manageable problem with someone who can evaluate the output—not a mandate to add AI everywhere.'
            ], []),
            ('What the assessment looks at', [
                'We examine the work around the proposed use case, not just the model or application. Topics can include:'
            ], [
                'Workflow: who performs the task, how often it happens and where time or rework is being lost.',
                'Inputs: what information is needed, who owns it and whether it is current enough to use.',
                'Data handling: whether personal, customer, contractual or otherwise sensitive information is involved.',
                'Quality: what a good answer looks like, which errors matter and who reviews the result.',
                'Access and tools: existing permissions, vendor settings and the systems a pilot would depend on.',
                'Alternatives: whether a checklist, search improvement or ordinary automation would solve the problem more simply.'
            ]),
            ('A prioritized recommendation, not a blanket green light', [
                'The output should explain what to try, what to defer and what needs fixing first. Depending on the agreed scope, that can mean a shortlist of use cases, a readiness-and-risk summary, practical tool-use guidance, and a pilot outline with an owner and review criteria.',
                'A recommendation to hold off is a valid result. If source documents are outdated, permissions are unclear or nobody can check the output, the next step may be documentation or access cleanup. An assessment does not make a tool safe for every type of data, and it is not a legal opinion or compliance certification.'
            ], []),
            ('Define a small pilot you can actually evaluate', [
                'For a suitable use case, define the starting task, approved inputs, human review and a way to compare the result with the current process. Useful measures might include review time, rework and whether the output meets the agreed quality standard. These are evaluation criteria, not promised savings.',
                'Before expanding access, decide what happens when the result is wrong, who can approve changes and when to stop the pilot. The review process matters as much as the first successful example. A pilot should leave the team with a decision it can defend: continue, adjust or stop.'
            ], []),
            ('What to bring to the first conversation', [
                'Tell us which task is frustrating, who does it and what you have already tried. A description of the systems involved and a non-sensitive example are enough to start. We can discuss an appropriate way to review more detailed material after defining scope and access.',
                'BPNY is led by Brandon Pierce, whose background includes enterprise IT operations, identity and access automation, SaaS administration and operational documentation. That systems perspective helps connect an AI idea to the permissions, people and processes it would need to work in practice.'
            ], [])
        ],
        'faqs': [
            ('Do we need to have chosen an AI platform?', 'No. Start with the task and the constraints. We can consider existing tools as part of the assessment rather than assume a new platform is required.'),
            ('Do we need to share customer data to get started?', 'No sensitive data is needed in an initial inquiry. Describe the workflow and the types of information involved. Any later access or sample review should be scoped and approved first.'),
            ('Does the assessment include a working automation?', 'Not by default. Assessment and implementation are different scopes. If a pilot or implementation is appropriate, we agree on its requirements, review process and deliverables separately.')
        ]
    },
    {
        'slug': 'workflow-automation',
        'name': 'Workflow & Onboarding Automation',
        'title': 'Workflow & Onboarding Automation Consulting | BPNY',
        'description': 'Reduce manual handoffs in onboarding, offboarding and everyday operations. BPNY helps teams map, automate, test and document practical business workflows.',
        'deck': 'Fewer manual handoffs. Clearer ownership. Work that keeps moving.',
        'intro': 'Workflow automation connects the steps people repeat across forms, approvals, accounts and business applications. BPNY helps small businesses and growing teams map those handoffs, identify what should be automated and implement scoped improvements with a clear owner and a documented way to handle exceptions.',
        'sections': [
            ('When the process only works because someone remembers', [
                'A new employee starts and three people send separate messages about access. A role changes but old permissions remain. A request moves between a spreadsheet, an inbox and a chat thread, and nobody can tell which is current. These are process problems before they are automation problems.',
                'This service is for teams with recurring work that depends on manual copying, reminders or a single person knowing every step. We start by understanding the process as it actually runs, including exceptions, rather than automating an ideal version that nobody follows.'
            ], []),
            ('Useful places to start', [
                'The best first workflow is usually specific, repeatable and owned by someone who can tell whether it worked. Depending on your systems and permissions, opportunities can include:'
            ], [
                'Employee onboarding: collecting approved information, routing tasks and tracking account or equipment readiness.',
                'Role changes: prompting access reviews and coordinating updates across responsible teams.',
                'Offboarding: coordinating approved account, ownership and equipment tasks with a clear checklist.',
                'Request intake: collecting the information needed for an approval instead of chasing it through messages.',
                'Recurring operations: reminders, status updates and handoffs between existing business applications.',
                'Documentation: recording the process, its owner and the steps someone can follow if the automation fails.'
            ]),
            ('Map first. Connect second.', [
                'We identify the trigger, required inputs, approvals, destination systems and completion conditions. Before making changes, we check available integrations, permissions and any constraints in your current tools. If an integration is unavailable or a process depends on judgment, that changes the design.',
                'Automation is not always the right answer. A clearer form, fewer approvals or a better checklist can remove friction without introducing another system to maintain. Where automation makes sense, the implementation scope should state exactly what it will and will not do.'
            ], []),
            ('Test the exceptions, not just the happy path', [
                'A workflow needs a plan for incomplete requests, duplicate events, permission errors and unavailable systems. Testing should cover the conditions that could leave a person without access or repeat an action unintentionally. Sensitive access changes need explicit approval boundaries; a notification is not proof that an account change succeeded.',
                'We agree on how changes will be tested and approved before they affect production work. Depending on the scope, handoff can include a process map, the configured workflow, test notes, an owner guide and a manual fallback. Maintenance responsibilities and any ongoing support are agreed separately.'
            ], []),
            ('Keep your team able to run it', [
                'A useful automation should not become a mystery only its builder understands. Document who owns the connected accounts, where failures are visible, how to update the workflow and when to use the fallback. Access should match the work being performed rather than rely on casually shared administrator credentials.',
                'For the first conversation, bring one workflow and describe the people, applications and recurring failure points involved. BPNY is led by Brandon Pierce, whose background includes identity and access automation, SaaS administration and enterprise IT operations. Based in East Aurora, NY, BPNY works with teams across the United States.'
            ], [])
        ],
        'faqs': [
            ('Do we need to replace our current tools?', 'Not necessarily. We first look at what your tools already support. New software is an option to evaluate, not an assumed requirement; compatibility and licensing need to be checked for your setup.'),
            ('Does workflow automation require AI?', 'No. Many onboarding, approval and notification workflows are better handled by explicit rules. AI is worth considering only where the task and review process justify it.'),
            ('Will offboarding be fully automatic?', 'Not necessarily, and that should not be assumed. Access revocation, data retention and account ownership can require approvals and system-specific handling. We define those controls and verify the intended changes as part of the agreed scope.')
        ]
    }
]


def render(page):
    path = 'services/' + page['slug'] + '/'
    url = BASE + path
    sections = []
    for i, (heading, paragraphs, bullets) in enumerate(page['sections']):
        body = ''.join('<p>' + e(p) + '</p>' for p in paragraphs)
        if bullets:
            body += '<ul>' + ''.join('<li>' + e(b) + '</li>' for b in bullets) + '</ul>'
        sections.append(f'<section class="service-chapter" id="chapter-{i}"><h2>{e(heading)}</h2>{body}</section>')
    index = ''.join(f'<a href="#chapter-{i}">{e(s[0])}</a>' for i, s in enumerate(page['sections']))
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in page['faqs'])
    related = ''.join(f'<li><a href="/services/{p["slug"]}/">{e(p["name"])}</a></li>' for p in PAGES if p != page)
    schema = {
        '@context': 'https://schema.org',
        '@graph': [
            {'@type': 'Service', '@id': url + '#service', 'name': page['name'], 'url': url, 'description': page['description'], 'provider': {'@id': BASE + '#business'}, 'areaServed': {'@type': 'Country', 'name': 'United States'}},
            {'@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE},
                {'@type': 'ListItem', 'position': 2, 'name': page['name'], 'item': url}
            ]}
        ]
    }
    case_links = {
        'fractional-it-consulting': ('saas-consolidation', '$160,000 in annual software savings', 'A six-month consolidation combined tool evaluation, process change with key stakeholders, migration and contract negotiation.'),
        'workflow-automation': ('access-automation', 'More than 1,200 requests a year without manual IT handling', 'Dynamic approval routing and integrated provisioning reduced manual coordination while retaining required approvals.'),
        'ai-readiness-assessment': ('ai-documentation', 'When the process changes, the documentation should follow', 'A Slack, Zapier and Notion workflow proposed documentation updates for owner review before publication.')
    }
    case_slug, case_title, case_summary = case_links[page['slug']]
    mail = 'mailto:info@bpnyitai.com?subject=' + quote('BPNY: ' + page['name'])
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(page['title'])}</title>
<meta name="description" content="{e(page['description'])}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#F2EDE2">
<meta property="og:type" content="website">
<meta property="og:site_name" content="BPNY">
<meta property="og:title" content="{e(page['title'])}">
<meta property="og:description" content="{e(page['description'])}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary">
<link rel="icon" type="image/svg+xml" href="/assets/logo/bpny-mark-icon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&amp;family=IBM+Plex+Mono:wght@400;500&amp;family=IBM+Plex+Sans:wght@400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css?v=case-studies-1">
<link rel="stylesheet" href="/assets/services.css?v=1">
</head>
<body class="service-page">
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap header-inner">
<a class="brand" href="/" aria-label="BPNY, home"><img src="/assets/logo/bpny-wordmark.svg" alt="BPNY/" width="104" height="40"></a>
<nav class="nav" aria-label="Main"><a href="/#services">Services</a><a class="nav-cases" href="/case-studies/">Case studies</a><a href="/#approach">Approach</a><a href="/#about">About</a><a class="button small" href="#contact">Get in touch</a></nav>
</div></header>
<main id="main">
<section class="service-opening wrap">
<nav class="label breadcrumb" aria-label="Breadcrumb"><a href="/">BPNY</a><span aria-hidden="true"> / </span><span>{e(page['name'])}</span></nav>
<p class="label">East Aurora, NY → nationwide</p>
<h1 class="display-xl">{e(page['name'])}</h1>
<p class="service-deck">{e(page['deck'])}</p>
<p class="body-l">{e(page['intro'])}</p>
<div class="actions"><a class="button" href="#contact">Discuss your project</a><a class="link-arrow" href="#chapter-0">What the work involves</a></div>
</section>
<div class="wrap service-reading">
<aside class="service-index"><p class="label">In this service</p><nav aria-label="On this page">{index}<a href="#questions">Common questions</a></nav><p class="service-author">Led by <a href="/#about">Brandon Pierce</a><br>IT &amp; AI consulting</p></aside>
<div class="service-body">{''.join(sections)}
<section class="service-chapter" id="questions"><h2>Common questions</h2>{faq}</section>
<section class="service-chapter"><p class="label">Selected professional experience</p><h2><a href="/case-studies/{case_slug}/">{e(case_title)}</a></h2><p>{e(case_summary)}</p><p>Work led or built by Brandon Pierce in professional roles, not BPNY client engagements.</p><a class="link-arrow" href="/case-studies/{case_slug}/">Read the case study</a></section>
<section class="service-chapter"><h2>Related services</h2><ul class="related-services">{related}</ul></section>
</div></div>
<section class="section ink service-contact" id="contact"><div class="wrap">
<p class="label">A useful first conversation</p><h2 class="display-l">Bring the problem.<br>We’ll work out the next step.</h2>
<p class="body-l">Tell us about your team, the systems involved and what is getting in the way. We’ll discuss fit and scope before making commitments. Please keep sensitive information out of your introductory email.</p>
<div class="actions"><a class="button" href="{mail}">Email about this service</a><a class="link-arrow" href="tel:+17165798965">Call (716) 579-8965</a><a class="link-arrow" href="/#contact">Use the inquiry form</a></div>
<p class="contact-note">The email button opens your email app; it does not send a message automatically. You can also write to <a href="mailto:info@bpnyitai.com">info@bpnyitai.com</a>.</p>
</div></section>
</main>
<footer class="site-footer"><div class="wrap footer-inner"><a href="/" aria-label="BPNY, home"><img src="/assets/logo/bpny-wordmark.svg" alt="BPNY/" width="88" height="34"></a><span class="label">BPNY · IT &amp; AI consulting · East Aurora, NY</span><a href="mailto:info@bpnyitai.com">info@bpnyitai.com</a><a href="/privacy/">Privacy</a></div></footer>
<script type="application/ld+json">{json.dumps(schema, indent=2)}</script>
</body>
</html>
'''


def main():
    for page in PAGES:
        target = ROOT / 'services' / page['slug'] / 'index.html'
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(page))
        print('Built', target.relative_to(ROOT))
    urls = [BASE] + [BASE + 'services/' + p['slug'] + '/' for p in PAGES] + [BASE + 'privacy/'] + [BASE + p for p in ['case-studies/', 'case-studies/saas-consolidation/', 'case-studies/access-automation/', 'case-studies/ai-documentation/']]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    xml += ''.join('  <url><loc>' + e(url) + '</loc></url>\n' for url in urls)
    xml += '</urlset>\n'
    (ROOT / 'sitemap.xml').write_text(xml)
    print('Sitemap URLs:', len(urls))


if __name__ == '__main__':
    main()
