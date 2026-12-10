import sys,json,html
from pathlib import Path
cmd,p=sys.argv[1],Path(sys.argv[2]); p.mkdir(parents=True,exist_ok=True)
if cmd=='init':
 f=p/'business.json'
 if not f.exists(): f.write_text(json.dumps({'schema_version':1,'idea':'','language':'en','audience':'','offer':'','budget_additional':0,'assumptions':[]},indent=2))
elif cmd=='dashboard':
 files=['business.json','research.md','brand.json','product.json','creative-brief.md','sales-kit.md']; rows=''.join(f'<li>{html.escape(f)}: {"present - review required" if (p/f).exists() else "pending"}</li>' for f in files)
 (p/'studio.html').write_text(f'<!doctype html><meta charset="utf-8"><title>Runbook Studio</title><style>body{{font:18px system-ui;max-width:720px;margin:60px auto;padding:20px}}li{{padding:12px;border-bottom:1px solid #ddd}}</style><h1>Runbook Studio</h1><p>Artifact inventory, not verification status.</p><ul>{rows}</ul>')
else: raise SystemExit('Use init or dashboard')
