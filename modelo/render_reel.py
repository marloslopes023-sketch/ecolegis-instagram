"""Renderiza um Reel (HTML com window.render(t) e window.DURATION) em MP4 1080x1920 30fps.
Uso: python3 render_reel.py modelo/reels/Reel01_Time.html saida.mp4 [--frames 1.5,5,9]
Com --frames, só salva esses instantes como PNG (para conferir antes do render completo)."""
import sys, pathlib, subprocess, os
from playwright.sync_api import sync_playwright
src = pathlib.Path(sys.argv[1]).resolve(); out = pathlib.Path(sys.argv[2]).resolve()
frames = None
if '--frames' in sys.argv: frames = [float(x) for x in sys.argv[sys.argv.index('--frames') + 1].split(',')]
M = pathlib.Path(__file__).parent
F = '/home/claude/fontpkg/node_modules/@fontsource/%s/files/%s-latin-%s-normal.woff2'
ff = ''.join(f"@font-face{{font-family:Poppins;font-weight:{w};src:url(file://{F % ('poppins','poppins',w)})}}" for w in (500, 600, 700, 800))
ff += ''.join(f"@font-face{{font-family:Inter;font-weight:{w};src:url(file://{F % ('inter','inter',w)})}}" for w in (400, 500, 600))
h = src.read_text().replace('/*FONTS*/', ff).replace('src="mascotes/', f'src="file://{M}/mascotes/').replace('url(fontes/', f'url(file://{M}/fontes/')
tmp = out.with_suffix('.render.html'); tmp.write_text(h)
FPS = 30
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    pg.goto('file://' + str(tmp)); pg.wait_for_load_state('load'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    if frames:
        for t in frames:
            pg.evaluate(f'render({t})'); pg.screenshot(path=str(out.parent / f'{out.stem}_t{t}.png'))
    else:
        dur = pg.evaluate('DURATION'); n = int(round(dur * FPS))
        part = out.with_name(out.stem + '.part.mp4')
        ff_cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-vcodec', 'mjpeg', '-framerate', str(FPS), '-i', '-',
                  '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(part)]
        proc = subprocess.Popen(ff_cmd, stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f'render({i / FPS})')
            proc.stdin.write(pg.screenshot(type='jpeg', quality=92))
        proc.stdin.close()
        if proc.wait() == 0: os.replace(part, out); print('ok', out, n, 'frames')
        else: print('ffmpeg falhou')
    b.close()
tmp.unlink()
