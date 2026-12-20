"""Build the manuscript and check that its navigation and page bounds survive."""
import os
import subprocess
from io import BytesIO
from pathlib import Path

import fitz
from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import HexColor
from reportlab.pdfgen.canvas import Canvas

os.chdir(Path(__file__).resolve().parent)
tmp = Path('tmp/pdfs')
out = Path('output/pdf')
tmp.mkdir(parents=True, exist_ok=True)
out.mkdir(parents=True, exist_ok=True)
for _ in range(2):
    job = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error',
                          '-no-shell-escape', '-output-directory=tmp/pdfs', 'paper.tex'],
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if job.returncode:
        raise RuntimeError(job.stdout.decode('utf8', 'replace')[-1800:])
log = (tmp/'paper.log').read_text('utf8', errors='replace')
for issue in ('Overfull', 'undefined references', 'undefined citations', 'multiply defined'):
    assert issue not in log, issue

title = 'Weak periodicity of measurable translational tilings of the plane'
nav = ['The result and the reduction','Independence under small translations',
       'Algebraic separation and scale clusters','Differential relations and tiling limits',
       'Local solutions and label changes','Normal displacements and crossings',
       'From local lines to global strips','A positive measure on the line',
       'Dimension and tangent measures','Flat subtori and densities',
       'From several spacings to one grid','Recurrent colors and auxiliary cuts',
       'Integer translation relations','Section systems and vertical means',
       'Persistence of columns','The lattice alternative',
       'Directional means and phases','Excluding three phases at level one',
       'Periodic replacements','A common period and rational coordinates',
       'Separating rational classes','Joining the classes on a circle',
       'Units and subgroup reductions','Fourier tests on two prime factors',
       'The first digits','Refining the horizontal prefixes',
       'Vertical sections and affine constraints','Integer compatibility and references']
highlight = HexColor('#00675E')
ink = HexColor('#182F44')
muted = HexColor('#506579')
pale = HexColor('#B7CDCD')
doc = PdfReader(tmp/'paper.pdf')
assert len(doc.pages) == len(nav), len(doc.pages)
writer = PdfWriter()
writer.clone_document_from_reader(doc)
writer.root_object.pop('/Outlines', None)
assert set(doc.named_destinations).issubset(writer.named_destinations)
for i, page in enumerate(writer.pages):
    w, h = float(page.mediabox.width), float(page.mediabox.height)
    buf = BytesIO()
    c = Canvas(buf, pagesize=(w,h))
    c.setStrokeColor(pale)
    c.setLineWidth(.55)
    c.line(65,h-49,w-65,h-49)
    c.line(65,48,w-65,48)
    c.setFillColor(highlight)
    c.setFont('Helvetica-Bold',8.25)
    c.drawString(65,h-40,'HARMONIC ANALYSIS     /     PLANAR TILINGS')
    c.setFillColor(muted)
    c.setFont('Helvetica',8.5)
    c.drawRightString(w-65,h-40,nav[i])
    c.drawString(65,32,'Research draft     /     20 December 2026')
    c.setFillColor(ink)
    c.setFont('Helvetica-Bold',8.5)
    c.drawRightString(w-65,32,f'{i+1:02}   /   {len(nav):02}')
    c.setFillColor(highlight)
    c.rect(65,47.3,(w-130)*(i+1)/len(nav),1.45,fill=1,stroke=0)
    c.save()
    buf.seek(0)
    page.merge_page(PdfReader(buf).pages[0])
    writer.add_outline_item(nav[i],i)
writer.add_metadata({'/Title':title, '/Author':'Letian Cheng'})
target=out/'paper.pdf'
with target.open('wb') as f:
    writer.write(f)
with fitz.open(target) as pdf:
    assert len(pdf.get_toc()) == len(nav)
    links = {x['uri'] for p in pdf for x in p.get_links() if 'uri' in x}
    assert len(links) == 6 and all(a.startswith('https://') for a in links), links
    print(sorted(links))
    with fitz.open(tmp/'paper.pdf') as plain:
        def destinations(page):
            return sorted((x.get('uri', ''), x.get('nameddest', ''), x.get('page', -1))
                          for x in page.get_links())
        for page, before in zip(pdf, plain):
            assert destinations(page) == destinations(before)
            for link in page.get_links():
                if 'uri' not in link:
                    assert 0 <= link['page'] < len(nav)
    for i,p in enumerate(pdf):
        rows=[r for r in p.get_text('blocks') if 51 < r[1] < p.rect.height-49]
        bottom=max(r[3] for r in rows)
        assert min(r[0] for r in rows)>54 and max(r[2] for r in rows)<p.rect.width-54
        assert bottom < p.rect.height - 51 and bottom > 395, (i+1,bottom)
print('Checked page bounds, navigation and external link annotations.')
