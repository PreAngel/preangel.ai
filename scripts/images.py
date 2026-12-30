"""Record image sizes and build WebP candidates for the small display slots."""

from pathlib import Path
from shutil import which
import subprocess

docs = Path(__file__).resolve().parents[1] / 'docs'
assets = docs / 'assets'
target = assets / 'responsive'
target.mkdir(exist_ok=True)
magick = ['magick'] if which('magick') else []
rows = ['# Generated with python3 scripts/images.py and ImageMagick.']
for image in sorted(assets.rglob('*')):
    if target in image.parents or image.suffix not in ('.jpg', '.webp', '.png'):
        continue
    w, h = map(int, subprocess.check_output(
        magick + ['identify', '-format', '%w %h', str(image)]).split())
    url = '/' + image.relative_to(docs).as_posix()
    rows.extend([url + ':', f'  width: {w}', f'  height: {h}'])
    sizes = []
    if image.parent.name == 'journal':
        sizes = [400, 768, 1200]
    elif image.parent.name == 'books' and image.stem != 'collection':
        sizes = [160, 240, 480, 720]
    elif image.name.startswith(('01-night-', '04-preangel-', '28-diffs-')) or 'clean-room-playbook' in url:
        sizes = [480, 800]
    candidates = []
    for size in sizes:
        if size >= w:
            continue
        dest = target / image.relative_to(assets).parent / f'{image.stem}-{size}.webp'
        dest.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run((magick or ['convert']) + [str(image), '-resize', str(size) + 'x',
                       '-strip', '-quality', '84', str(dest)], check=True)
        candidates.append('/' + dest.relative_to(docs).as_posix() + f' {size}w')
    if candidates:
        rows.append('  srcset: ' + ', '.join(candidates + [f'{url} {w}w']))
(docs / '_data/images.yml').write_text('\n'.join(rows) + '\n')
