import re,html,sys,os,base64
F=sys.argv[1]
src=open(F+'.md',encoding='utf8').read().split('\n');out=[];sig=False
for l in src:
    if not l.strip(): continue
    if l.strip()=='&nbsp;': out.append('<div style="height:70px"></div>');sig=True;continue
    cls='sig' if sig else ''
    h=re.match(r'^## (.*)$',l)
    if h:
        out.append(f'<h2>{html.escape(h.group(1))}</h2>'); continue
    m=re.match(r'^\s*- (.*)$',l)
    if m: l='– '+m.group(1); cls='li'
    t=html.escape(l,quote=False);t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t);t=re.sub(r'\*(.+?)\*',r'<i>\1</i>',t)
    out.append(f'<p class="{cls}">{t}</p>')
LOGO=os.environ.get('LOGO')
HEAD=FOOT='<div style="text-align:center;margin-top:36px;font-size:8pt;font-weight:bold;color:#595959;line-height:1.3">JURIX GLOBAL - Asesoría Legal &amp; Financiera<br>Ab. Mario Fernando Tufiño Valladares<br>abg.tufino@outlook.com<br>fernandotufino@hotmail.com<br>Telf.: 0987804294 / 0989996634<br>TikTok: @jurixglobal</div>'
if LOGO:
    b=base64.b64encode(open(LOGO,'rb').read()).decode()
    HEAD=f'<div style="text-align:center;padding-bottom:8px;margin-bottom:24px"><img src="data:image/png;base64,{b}" alt="Jurix Global" style="width:208px;height:auto"></div>'
    FOOT='<div style="text-align:center;margin-top:36px;font-size:8pt;font-weight:bold;color:#595959;line-height:1.3">JURIX GLOBAL - Asesoría Legal &amp; Financiera<br>Ab. Mario Fernando Tufiño Valladares<br>abg.tufino@outlook.com<br>fernandotufino@hotmail.com<br>Telf.: 0987804294 / 0989996634<br>TikTok: @jurixglobal</div>'
page=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{sys.argv[2]}</title><style>
body{{margin:0;background:#e9e9e9;font-family:Arial,Helvetica,sans-serif;color:#111}}
.page{{background:#fff;max-width:794px;margin:24px auto;padding:80px 70px 80px 95px;box-shadow:0 2px 8px rgba(0,0,0,.2);box-sizing:border-box}}
p{{font-size:12pt;line-height:1.5;text-align:justify;margin:0 0 10pt}} p.sig{{text-align:left;margin:0}} p.li{{margin-left:36pt}} h2{{font-size:13pt;color:#1F3864;border-bottom:1px solid #1F3864;margin:18pt 0 8pt;padding-bottom:2pt}}
@media(max-width:600px){{.page{{margin:0;padding:24px 16px}}}}</style></head><body><div class="page">{HEAD}{"".join(out)}{FOOT}</div></body></html>'''
open(F+'.html','w',encoding='utf8').write(page)
