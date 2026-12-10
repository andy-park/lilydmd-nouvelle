from pathlib import Path
import shutil,runpy
root=Path(__file__).resolve().parents[1]
runpy.run_path(str(root/'deployment/check_preview.py'))
out=root/'preview-dist'
if out.exists():shutil.rmtree(out)
out.mkdir()
shutil.copy2(root/'index.html',out/'index.html')
for d in ('ko','css','js','images'):shutil.copytree(root/d,out/d)
(out/'_headers').write_text('/*\n  X-Robots-Tag: noindex, nofollow\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: no-referrer\n  X-Frame-Options: DENY\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n')
