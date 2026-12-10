from pathlib import Path
import shutil,runpy
root=Path(__file__).resolve().parents[1]
runpy.run_path(str(root/'deployment/build_preview.py'))
(root/'preview-dist/_headers').unlink()
shutil.make_archive(str(root/'nouvelle-wix-b415'),'zip',root/'preview-dist')
