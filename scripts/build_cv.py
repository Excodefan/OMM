#!/usr/bin/env python3
"""Generează CV-urile PDF (EN/RO) din textele site-ului.
Rulare:  python3 scripts/build_cv.py   (necesită: pip install reportlab pyyaml)
Rezultat: public/cv/Ovidiu-Mihaila-CV-EN.pdf și ...-RO.pdf
"""
import re, sys, pathlib, yaml
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether, HRFlowable
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ROOT / 'src/content/pages'
OUT = ROOT / 'public/cv'
FD = pathlib.Path('/usr/share/fonts/truetype/liberation')
for n, f in [('S', 'LiberationSans-Regular.ttf'), ('S-B', 'LiberationSans-Bold.ttf'), ('S-I', 'LiberationSans-Italic.ttf')]:
    pdfmetrics.registerFont(TTFont(n, str(FD / f)))
pdfmetrics.registerFontFamily('S', normal='S', bold='S-B', italic='S-I', boldItalic='S-B')

INK, ACC, MUTED, LINE = colors.HexColor('#282826'), colors.HexColor('#b56542'), colors.HexColor('#665f56'), colors.HexColor('#ded7cb')
st = dict(
    name=ParagraphStyle('name', fontName='S-B', fontSize=22, leading=26, textColor=INK),
    sub=ParagraphStyle('sub', fontName='S', fontSize=9.5, leading=13, textColor=MUTED),
    h=ParagraphStyle('h', fontName='S-B', fontSize=9.5, leading=12, textColor=ACC, spaceBefore=12, spaceAfter=4),
    body=ParagraphStyle('body', fontName='S', fontSize=9.2, leading=12.8, textColor=INK, spaceAfter=3.5),
    role=ParagraphStyle('role', fontName='S-B', fontSize=10.5, leading=13, textColor=INK),
    org=ParagraphStyle('org', fontName='S', fontSize=9.5, leading=12.5, textColor=INK),
    meta=ParagraphStyle('meta', fontName='S', fontSize=8.6, leading=11.5, textColor=MUTED, spaceAfter=3),
    areas=ParagraphStyle('areas', fontName='S-I', fontSize=8.6, leading=11.5, textColor=MUTED, spaceAfter=2),
)
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
L = {
  'en': dict(profile='PROFILE', exp='PROFESSIONAL EXPERIENCE', early='EARLIER CAREER (1993–2009)', areas='Key areas', sub='Technology · Project management · Digital transformation'),
  'ro': dict(profile='PROFIL', exp='EXPERIENȚĂ PROFESIONALĂ', early='ÎNCEPUT DE CARIERĂ (1993–2009)', areas='Domenii', sub='Tehnologie · Managementul proiectelor · Transformare digitală'),
}
EARLY = {'Piatra Neamț', 'SSI North America', 'Weber Marking Systems', 'Sefrad Digital', 'Romforest SA'}
EARLY_ORG = lambda o: any(e in o for e in EARLY)

def about_intro(lang):
    t = (PAGES / f'about-{lang}.mdoc').read_text(encoding='utf-8')
    m = re.search(r'^intro:\s*"(.*)"\s*$', t, re.M)
    return m.group(1).replace('\\"', '"')

def build(lang):
    data = yaml.safe_load((PAGES / f'experience-{lang}.yaml').read_text(encoding='utf-8'))
    T = L[lang]
    doc = SimpleDocTemplate(str(OUT / f'Ovidiu-Mihaila-CV-{lang.upper()}.pdf'), pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=16*mm, bottomMargin=16*mm,
        title=f'Ovidiu Mihail Mihăilă — CV', author='Ovidiu Mihail Mihăilă')
    s = [Paragraph('Ovidiu Mihail Mihăilă', st['name']), Paragraph(T['sub'], st['sub']),
         Paragraph('omihaila.com &nbsp;·&nbsp; linkedin.com/in/ovidiu-mihail-mihaila', st['sub']),
         Spacer(1, 4), HRFlowable(width='100%', thickness=.8, color=LINE, spaceBefore=4, spaceAfter=2),
         Paragraph(T['profile'], st['h']), Paragraph(esc(about_intro(lang)), st['body']),
         Paragraph(T['exp'], st['h'])]
    early_started = False
    for r in data['items']:
        early = EARLY_ORG(r['organization'])
        if early and not early_started:
            s.append(Paragraph(T['early'], st['h'])); early_started = True
        paras = [p.strip() for p in re.split(r'\n\s*\n', r['text']) if p.strip()]
        if early: paras = paras[:1]
        block = [Paragraph(esc(r['role']), st['role']), Paragraph(esc(r['organization']), st['org']),
                 Paragraph(esc(r['period'] + (' · ' + r['location'] if r['location'] else '')), st['meta'])]
        body = [Paragraph(esc(p), st['body']) for p in paras]
        if r['areas']: body.append(Paragraph(f"{T['areas']}: " + esc(' · '.join(r['areas'])), st['areas']))
        s.append(KeepTogether(block + body[:1])); s += body[1:]; s.append(Spacer(1, 6))
    def footer(c, d):
        c.saveState(); c.setFont('S', 7.5); c.setFillColor(MUTED)
        c.drawString(18*mm, 9*mm, 'Ovidiu Mihail Mihăilă — omihaila.com'); c.drawRightString(A4[0]-18*mm, 9*mm, str(d.page)); c.restoreState()
    doc.build(s, onFirstPage=footer, onLaterPages=footer)

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for lang in ('en', 'ro'): build(lang)
    print('CV generat în', OUT)
