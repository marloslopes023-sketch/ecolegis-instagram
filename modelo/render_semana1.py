import re,sys,pathlib
from playwright.sync_api import sync_playwright
src=pathlib.Path('/home/claude/canvas/project'); out=pathlib.Path('/home/claude/render/out'); out.mkdir(exist_ok=True)
F='/home/claude/fontpkg/node_modules/@fontsource/poppins/files/poppins-latin-%s-normal.woff2'
ff=''.join(f"@font-face{{font-family:Poppins;font-weight:{w};src:url(file://{F%w}) format('woff2')}}" for w in (500,600,700,800))
lists={'Checklist':{'dicas':['Publique a pauta com antecedência','Confira o quórum antes de cada votação','Siga o tempo de fala do Regimento','Abra as inscrições da tribuna antes da sessão','Registre os votos de forma nominal e pública']}}
posts=[('2026-12-15','Main'),('2026-12-16','Transparencia'),('2026-12-17','Quorum'),('2026-12-18','Solucao'),('2026-12-19','Checklist'),('2026-12-20','Conversa'),('2026-12-21','Expediente')]
with sync_playwright() as p:
  b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
  for d,n in posts:
    h=(src/f'{n}.dc.html').read_text()
    h=re.sub(r'<script src="./support.js"></script>','',h)
    h=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>',f'<style>{ff}</style>',h)
    h=re.sub(r'<script type="text/x-dc".*?</script>','',h,flags=re.S)
    for t in ('<x-dc>','</x-dc>','<helmet>','</helmet>'): h=h.replace(t,'')
    def exp(m):
      key,var,body=m.group(1),m.group(2),m.group(3)
      return ''.join(body.replace('{{'+var+'}}',it) for it in lists[n][key])
    h=re.sub(r'<sc-for list="\{\{(\w+)\}\}" as="(\w+)"[^>]*>(.*?)</sc-for>',exp,h,flags=re.S)
    tmp=out/f'{n}.html'; tmp.write_text(h)
    pg.goto('file://'+str(tmp)); pg.wait_for_timeout(400)
    pg.screenshot(path=str(out/f'{d}.png'),clip={'x':0,'y':0,'width':1080,'height':1350})
    print(d,n, pg.evaluate("document.fonts.check('800 40px Poppins')"))
  b.close()
