import sys,pathlib
from playwright.sync_api import sync_playwright
# Uso: python3 render_anonovo.py saida.png
src=pathlib.Path(__file__).parent
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
  pg=b.new_page(viewport={'width':1080,'height':1350}); pg.on('pageerror',lambda e:print('ERRO',e))
  pg.goto((src/'AnoNovo.html').resolve().as_uri()); pg.wait_for_timeout(1200)
  pg.screenshot(path=sys.argv[1]); b.close()
