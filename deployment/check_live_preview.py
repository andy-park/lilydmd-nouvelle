"""Read-only HTTP smoke tests for the public staging site. No patient data."""
from urllib.request import urlopen, Request
from urllib.error import HTTPError
from urllib.parse import urljoin
import sys

base = "https://lilydmd-nouvelle.andrewpark-ny.workers.dev/"
errors = []
def check(ok, message):
    print(("PASS " if ok else "FAIL ") + message)
    if not ok: errors.append(message)
def get(path):
    try:
        with urlopen(Request(urljoin(base, path), headers={"User-Agent": "NouvellePreviewQA/1.0"}), timeout=20) as r:
            return r.status, r.headers, r.read()
    except HTTPError as e:
        return e.code, e.headers, b""
for path, marker in [("", b"appointment-preview"), ("concept-b-v467.html", b"appointment-preview"), ("concept-b-v467-ko.html", b"appointment-preview")]:
    status, headers, body = get(path)
    check(status == 200 and marker in body and b'appointment-preview' in body, "B4.6.7 page: " + (path or "/"))
    for name, value in [("X-Robots-Tag", "noindex"), ("X-Content-Type-Options", "nosniff"), ("X-Frame-Options", "DENY"), ("Referrer-Policy", "no-referrer")]:
        check(value.lower() in headers.get(name, "").lower(), (path or "/") + " " + name)
for path in ["docs/SECURITY_AND_LAUNCH.md", "deployment/build_preview.py", "concept-b-v3.html", "wrangler.jsonc"]:
    status, _, _ = get(path)
    check(status in (403, 404), "Excluded asset: " + path)
for path in ["css/concept-b-v41.css", "js/concept-b-v464.js", "images/dmd-1200.webp"]:
    status, _, body = get(path)
    check(status == 200 and bool(body), "Required asset: " + path)
sys.exit(bool(errors))
