---
name: runbook-studio
description: Coordinate an idea-to-business project across research, branding, launch, content and sales. Use for startup prototypes, freelance service packages and multilingual workshops.
---

# Runbook Studio

When Creator Runbook delivers a film, record its project ID in `business.json` as `creator_project` and regenerate the inventory. The resulting link opens the local cut and destination-specific copy for review. Use the port of the running Creator dashboard as `creator_port` for a custom address.

Create a project directory using `python scripts/studio.py init PROJECT`. Record the original brief and language in business.json. Preserve user-supplied facts; mark assumptions. Invoke research-runbook, brand-runbook, launch-runbook and growth-runbook in order, skipping completed stages only after inspecting their outputs. Locate Creator Runbook independently and read its actual instructions before handing off brand.json and creative-brief.md; never assume its interface. If unavailable, leave content pending. Use `python scripts/studio.py dashboard PROJECT` to generate a local status page. Require approval before publishing, spending, sending outreach or provisioning infrastructure. Keep healthcare examples educational and synthetic. Never mark a stage verified merely because files exist.
