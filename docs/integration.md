# Companion skills

Install Brand Runbook from https://github.com/maazbin/brand-runbook and Creator Runbook from https://github.com/maazbin/creator-runbook. Read their current SKILL.md instructions. Pass the project brand.json, generated assets and creative-brief.md; adapt to the actual Creator interface. Run `python skills/runbook-studio/scripts/studio.py dashboard examples/sehat-simple` to generate a local inventory. Serve the example using `python -m http.server 8000 --directory examples/sehat-simple/site`.

## Review a creator delivery

Pass the generated creative brief and any approved series direction to the production agent. Once the creator project exists, copy its ID from the Creator dashboard URL into the business project's `business.json` under `creator_project`. If the creator server uses a different port, add its number as `creator_port`.

Start the Creator Runbook dashboard on the same machine. Regenerate the business inventory with the existing `dashboard` command and follow **Preview cuts and platform posts**. The link opens the actual project, including each available destination's attachment and copy. Publication status continues to live in the Creator desk.
