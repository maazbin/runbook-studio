import sys,json,html,re
from pathlib import Path
cmd,p=sys.argv[1],Path(sys.argv[2]); p.mkdir(parents=True,exist_ok=True)
if cmd=='init':
 f=p/'business.json'
 if not f.exists(): f.write_text(json.dumps({'schema_version':1,'idea':'','language':'en','audience':'','offer':'','budget_additional':0,'assumptions':[]},indent=2))
elif cmd=='dashboard':
 business_path = p / 'business.json'
 business = json.loads(business_path.read_text(encoding='utf-8-sig')) if business_path.exists() else {}
 creator_link = ''
 project = business.get('creator_project')
 if project:
    port = business.get('creator_port', 4177)
    if not isinstance(project, str) or not re.fullmatch(r'[a-z0-9][a-z0-9_-]{0,62}', project):
        raise SystemExit('Use the Creator Runbook project ID for creator_project.')
    if type(port) is not int or not 1 <= port <= 65535:
        raise SystemExit('creator_port must be an integer between 1 and 65535.')
    creator_link = f'<p><a href="http://127.0.0.1:{port}/?project={project}#Platforms">Preview cuts and platform posts</a></p>'
 files=['business.json','research.md','brand.json','product.json','creative-brief.md','sales-kit.md']; rows=''.join(f'<li>{html.escape(f)}: {"present - review required" if (p/f).exists() else "pending"}</li>' for f in files)
 (p/'studio.html').write_text(f'<!doctype html><meta charset="utf-8"><title>Runbook Studio</title><style>body{{font:18px system-ui;max-width:720px;margin:60px auto;padding:20px}}li{{padding:12px;border-bottom:1px solid #ddd}}</style><h1>Runbook Studio</h1><p>Artifact inventory, not verification status.</p>{creator_link}<ul>{rows}</ul>', encoding='utf-8')
else: raise SystemExit('Use init or dashboard')
