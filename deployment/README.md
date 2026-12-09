# Static deployment preparation
Do not deploy repository root as production. Build a separate allowlisted output.
Run: python3 deployment/build_preview.py
Output: preview-dist/ (local, not committed).
Cloudflare Pages preview configuration: build command python3 deployment/build_preview.py; output directory preview-dist.
The build copies B4.1 English and Korean pages, shared styles/scripts and only referenced local images. It retains noindex and fictional demo. It does not enable email or change DNS.
Production requires approved content, secure form delivery, privacy review, canonical URLs, redirects, and practice authorization.

## Quality gate
Run `python3 deployment/check_preview.py` before `python3 deployment/build_preview.py`. Static checks do not replace browser, accessibility, performance or security testing.
