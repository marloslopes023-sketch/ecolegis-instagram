import re,sys,pathlib
from playwright.sync_api import sync_playwright
# Renderiza as artes da semana de 05 a 11/01/2027 a partir dos .dc.html desta pasta.
src=pathlib.Path(__file__).parent; repo=src.parent
out=repo/'semana-2027-01-05'; out.mkdir(exist_ok=True)
tmpd=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else out; tmpd.mkdir(exist_ok=True)
F='/home/claude/fontpkg/node_modules/@fontsource/%s/files/%s-latin-%s-normal.woff2'
ff=''.join(f"@font-face{{font-family:Poppins;font-weight:{w};src:url(file://{F%('poppins','poppins',w)}) format('woff2')}}" for w in (500,600,700,800))
ff+=''.join(f"@font-face{{font-family:Inter;font-weight:{w};src:url(file://{F%('inter','inter',w)}) format('woff2')}}" for w in (400,500,600))
ff+="@font-face{font-family:Inter;font-weight:700;src:url(file://%s) format('woff2')}"%(F%('inter','inter',600))
posts=[('2027-01-05','VotoTablet'),('2027-01-06','TransparenciaMaoDupla'),('2027-01-07','MaioriaSimplesAbsoluta'),('2027-01-08','PlacarTelao'),('2027-01-09','ChecklistTribuna'),('2027-01-10','EnqueteMomento'),('2027-01-11','PedidoVista')]
with sync_playwright() as p:
  b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
  for d,n in posts:
    h=(src/f'{n}.dc.html').read_text()
    h=re.sub(r'<script src="./support.js"></script>','',h)
    h=re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>',f'<style>{ff}</style>',h)
    h=re.sub(r'<script type="text/x-dc".*?</script>','',h,flags=re.S)
    for t in ('<x-dc>','</x-dc>','<helmet>','</helmet>'): h=h.replace(t,'')
    h=h.replace('src="mascotes/','src="file://'+str(src/'mascotes')+'/')
    tmp=tmpd/f'{n}.html'; tmp.write_text(h)
    pg.goto('file://'+str(tmp)); pg.wait_for_load_state('load'); pg.wait_for_timeout(500)
    # checa overflow: algum elemento ultrapassa o quadro?
    over=pg.evaluate("""()=>{const r=[];document.querySelectorAll('body *').forEach(e=>{const b=e.getBoundingClientRect();if(e.closest('svg[aria-hidden]')&&e.tagName!=='svg')return;if((b.bottom>1350.5||b.right>1080.5)&&!(e.style.position==='absolute'))r.push(e.tagName+':'+(e.textContent||'').slice(0,30))});return r}""")
    pg.screenshot(path=str(out/f'{d}.png'),clip={'x':0,'y':0,'width':1080,'height':1350})
    print(d,n, pg.evaluate("document.fonts.check('800 40px Poppins') && document.fonts.check('400 30px Inter')"), over[:5])
  b.close()
