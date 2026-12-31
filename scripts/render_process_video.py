"""process.html 을 장면마다 찍어 docs/process_flow.mp4, docs/process_flow.gif 로 만든다. 필요: playwright, Chrome, ffmpeg"""
import subprocess, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parent.parent; T = Path(tempfile.mkdtemp()); FPS = 12; MOVE, HOLD = 11, 29; k = 0
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"]); g = b.new_page(viewport={"width": 1080, "height": 2200})
    g.goto(f"file://{R}/process.html"); g.evaluate("document.body.classList.add('cap-mode')"); g.wait_for_timeout(700); n = g.evaluate("document.querySelectorAll('.nd').length")
    H = max(g.evaluate("i=>{__seek(i,1);return document.querySelector('.cap').getBoundingClientRect().bottom+24}", i) for i in range(n)); H = int(H)//2*2
    def snap(rep=1):
        global k
        f = T/f"{k:05d}.png"; g.screenshot(path=str(f), clip=dict(x=0, y=0, width=1080, height=H)); k += 1
        for _ in range(rep-1): (T/f"{k:05d}.png").symlink_to(f); k += 1
    for i in range(n):
        if i:
            for q in range(MOVE): g.evaluate("([i,q])=>__seek(i,q)", [i, q/MOVE]); snap()
        g.evaluate("i=>__seek(i,1)", i); snap(HOLD+(20 if i == n-1 else 0))
    b.close()
src = ["-framerate", str(FPS), "-i", str(T/"%05d.png")]; run = lambda *a: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *src, *a], check=True)
run("-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-movflags", "+faststart", str(R/"docs/process_flow.mp4"))
run("-vf", "fps=6,scale=760:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse=dither=none:diff_mode=rectangle", str(R/"docs/process_flow.gif")); print(k/FPS, "초", H)
