<p align="center"><img src="docs/images/hero.svg" alt="Runbook Studio — From idea to business." width="100%"></p>

<p align="center"><img src="https://img.shields.io/badge/status-prototype%20v0.1-818cf8?style=flat-square" alt="Prototype"><img src="https://img.shields.io/badge/Agent%20Skills-modular-334155?style=flat-square" alt="Modular skills"><img src="https://img.shields.io/badge/local-first-14b8a6?style=flat-square" alt="Local first"><img src="https://img.shields.io/badge/paid%20API-not%20required-818cf8?style=flat-square" alt="No paid API required"></p>

<p align="center"><a href="#the-workflow">Workflow</a> · <a href="#the-toolkit">Toolkit</a> · <a href="#quick-start">Quick start</a> · <a href="#try-a-real-example">Example</a> · <a href="#roadmap">Roadmap</a></p>

## One idea. A complete business workflow.

Runbook Studio connects reusable AI agent skills for research, branding, software delivery, content and sales. Start locally, keep the artifacts, and move to cloud infrastructure only when you need it.

> Build a bilingual digital business for small organizations. Research the opportunity, establish the brand, build the website and prepare a sales kit. Ask before spending or publishing.

## The workflow

```mermaid
flowchart LR
 A[Idea] --> B[Research]
 B --> C[Brand]
 C --> D[Launch]
 C --> E[Creator]
 D --> F[Growth]
 E --> F
 F --> G[Review and iterate]
```

![Runbook ecosystem architecture](docs/images/ecosystem.svg)

## The toolkit

| Module | Output | Location |
| --- | --- | --- |
| Research | Evidence, hypotheses, validation plan | [Skill](skills/research-runbook/SKILL.md) |
| Brand | Identity, editable assets, design tokens | [Brand Runbook](https://github.com/maazbin/brand-runbook) |
| Launch | Application plan, tests, deployment gates | [Skill](skills/launch-runbook/SKILL.md) |
| Creator | Film and platform production | [Creator Runbook](https://github.com/maazbin/creator-runbook) |
| Growth | Offer, pricing hypotheses, outreach drafts | [Skill](skills/growth-runbook/SKILL.md) |
| Studio | Project inventory and orchestration | [Skill](skills/runbook-studio/SKILL.md) |

## Quick start

```bash
git clone https://github.com/maazbin/runbook-studio.git
cd runbook-studio
python skills/runbook-studio/scripts/studio.py init my-business
python skills/runbook-studio/scripts/studio.py dashboard my-business
```

Open `my-business/studio.html` for the local artifact inventory. Install the skill directories in your agent's supported skills location, and install the companion skills separately.

```text
Use https://github.com/maazbin/runbook-studio.
Read skills/runbook-studio/SKILL.md and the companion skill instructions.
Help me turn my idea into a business prototype.
Keep additional costs at zero and ask before publishing or spending.
```

## Try a real example

**SehatSimple** is a fictional bilingual health education project, not a clinical application.

```bash
python skills/runbook-studio/scripts/studio.py dashboard examples/sehat-simple
python -m http.server 8000 --directory examples/sehat-simple/site
```

Open http://localhost:8000 to try the English/Urdu landing page.

[Business brief](examples/sehat-simple/business.json) · [Brand contract](examples/sehat-simple/brand.json) · [Research plan](examples/sehat-simple/research.md) · [Sales kit](examples/sehat-simple/sales-kit.md) · [Integration guide](docs/integration.md)

## Start free. Scale deliberately.

| Stage | Tools |
| --- | --- |
| Local prototype | Python, HTML, CSS, JavaScript |
| Hosted application | GitHub, Cloudflare Pages, Supabase (subject to limits) |
| Custom backend | AWS CLI and EC2, with explicit cost approval |

See [deployment gates](skills/launch-runbook/references/deployment.md). Cloud deployment is documented, not automated or verified yet.

## Roadmap

- [x] Initial modular skill instructions
- [x] Shared brand contract and sample business
- [x] Local artifact inventory generator
- [ ] Tested Creator and Brand handoffs
- [ ] Interactive studio dashboard
- [ ] Automated integration tests
- [ ] Verified cloud deployment examples

No mandatory paid API, no automatic outreach, no unapproved infrastructure. The current release is a prototype, not a production-ready business automation platform.

<p align="center"><strong>From idea to business.</strong><br>Made by <a href="https://github.com/maazbin">Maaz</a>.</p>
