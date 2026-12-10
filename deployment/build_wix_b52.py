from pathlib import Path
import shutil, runpy, re
root = Path(__file__).resolve().parents[1]
runpy.run_path(str(root / 'deployment/build_preview.py'))
dist = root / 'preview-dist'
(dist / '_headers').unlink()
for name, ko, form_id in [('index.html', False, '7536562812496118838'), ('ko/index.html', True, '7536569258734519352')]:
    path = dist / name
    html = path.read_text()
    url = 'https://andrewparkny.wixforms.com/f/' + form_id
    title = '진료 예약 신청' if ko else 'Appointment request'
    fallback = '새 창에서 예약 양식 열기' if ko else 'Open appointment form in a new window'
    block = f'<div class="appointment-demo" id="appointment-preview" style="padding:0;border:0;background:transparent;box-shadow:none"><iframe title="{title}" src="{url}" loading="lazy" style="display:block;width:100%;height:700px;border:0" referrerpolicy="no-referrer"></iframe><p style="text-align:center;font-size:0.85rem;margin:12px 0 0"><a href="{url}" target="_blank" rel="noopener noreferrer">{fallback}</a></p></div>'
    html, count = re.subn(r'<div class="appointment-demo" id="appointment-preview">[\s\S]*?</button></div>', lambda _: block, html)
    assert count == 1 and html.count('<iframe') == 1
    html = html.replace('B4.15', 'B5.2')
    path.write_text(html)
    print('PASS integration', name)
shutil.make_archive(str(root / 'nouvelle-wix-b52'), 'zip', dist)
print('Created nouvelle-wix-b52.zip')
