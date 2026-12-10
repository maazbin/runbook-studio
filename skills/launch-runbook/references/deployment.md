# Deployment gates
1. Local: serve static files with `python -m http.server 8000 --directory site`; test routes and forms.
2. GitHub: inspect git status and secrets; after approval create/push the chosen repository with authenticated gh.
3. Cloudflare Pages: connect the repository or use `npx wrangler pages deploy site --project-name NAME` after checking current free limits and account. Verify the returned URL.
4. Supabase: create only after approval; enable RLS on every exposed table; use least privilege policies and test unauthorized reads/writes. Never expose service-role credentials.
5. AWS: inspect identity with `aws sts get-caller-identity`, region and existing instance. Estimate EC2/EBS/IPv4 charges. After explicit cost approval, use an existing authorized instance via SSH or SSM, copy app, install pinned dependencies, run under a non-root service account and configure TLS/reverse proxy. Restrict ingress. Verify health endpoint and document rollback and cleanup. Never assume free tier.
