from pathlib import Path
import re
import shutil
from urllib.parse import unquote
root = Path(__file__).resolve().parents[1]
out = root / "wix-preview-dist"
pages = ["concept-b-v42.html", "concept-b-v42-ko.html"]
assets = {"styles.css", "css/concept-b-v4.css", "css/concept-b-v41.css", "js/concept-b-v42.js", "images/socialShare.png"}
for page in pages:
    html = (root / page).read_text(encoding="utf-8")
    if "noindex,nofollow" not in html or 'id="appointment-preview"' not in html or re.search(r'<(?:form|iframe)\b', html, re.I) or "wixforms.com" in html or any("disabled" not in tag for tag in re.findall(r'<input\b[^>]*>', html, re.I)):
        raise SystemExit("Preview safeguards missing: " + page)
    for srcset in re.findall(r'srcset="([^"]+)"', html):
        for candidate in srcset.split(","):
            ref = candidate.strip().split()[0]
            if ref.startswith("images/"):
                assets.add(unquote(ref))
    for ref in re.findall(r'(?:src|href)="([^"]+)"', html):
        if ref.startswith("images/"):
            assets.add(unquote(ref))
for name in sorted(assets | set(pages)):
    src = root / name
    if not src.is_file():
        raise SystemExit("Missing asset: " + name)
if out.exists():
    shutil.rmtree(out)
out.mkdir()
for name in sorted(assets | set(pages)):
    dest = out / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(root / name, dest)
shutil.copy2(out / pages[0], out / "index.html")
shutil.make_archive(str(root / "nouvelle-wix-b42"), "zip", out)
print("Wix preview ZIP prepared; no production submission enabled.")
