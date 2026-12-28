"""Check the reading edition or stage self-contained pdfLaTeX sources."""
from pathlib import Path
import re
import sys
from zipfile import ZipFile, ZIP_DEFLATED

staging = '--packages' in sys.argv
count = 0
for src in sorted(Path('papers').glob('*.tex')):
    name = src.stem
    text = src.read_text()
    log = Path('build', name+'.log').read_text(errors='replace')
    pdf = Path('pdf', name+'.pdf')
    if not pdf.read_bytes().startswith(b'%PDF') or pdf.read_bytes() != Path('build',pdf.name).read_bytes():
        raise SystemExit(f'Rebuild {pdf}')
    for warning in ('undefined references','multiply defined','LaTeX Warning:', 'Overfull', 'duplicate ignored','Missing character:'):
        if warning in log:
            raise SystemExit(f'{warning} in {name}')
    files = [Path(p) for p in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', text)]
    for item in files:
        if not item.exists() or str(item) not in log:
            raise SystemExit(f'Check {item} in {src}')
    if 'READING INDEX' in text:
        continue
    count += 1
    if staging:
        dest = Path('build/packages')
        dest.mkdir(exist_ok=True)
        with ZipFile(dest/(name+'.zip'), 'w', ZIP_DEFLATED) as out:
            out.write(src,'main.tex')
            for item in files:
                out.write(item)
for guide in [*Path('.').glob('*.md'),Path('review/lineage.md')]:
    for link in re.findall(r'\]\(([^) #]+)',guide.read_text()):
        if link.startswith(('papers/','pdf/','figures/','../papers/','../pdf/','archive/edge/')) and not (guide.parent/link).exists():
            raise SystemExit(f'Missing {link} in {guide}')
print(f'{count} active TeX manuscripts verified' + (' and packaged' if staging else ''))

