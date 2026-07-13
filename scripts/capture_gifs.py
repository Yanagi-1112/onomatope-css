# onomatope-css の README 用デモGIFを生成する。
# CSSアニメーションを pause して currentTime を進めながら1フレームずつ撮る
# （リアルタイム録画より滑らかで、ループも決定的になる）
import io
import os
from playwright.sync_api import sync_playwright
from PIL import Image

URL = "http://localhost:8765/"
OUT = r"I:\dev\onomatope-css\docs"
os.makedirs(OUT, exist_ok=True)

FPS = 10
STEP_MS = 1000 // FPS

PAUSE_JS = "document.getAnimations({subtree:true}).forEach(a => { try { a.pause() } catch(e){} })"
SEEK_JS = """t => document.getAnimations({subtree:true}).forEach(a => {
  try { a.currentTime = t } catch(e){}
})"""


def grab(page, clip, seconds, out_name, width=760):
    frames = []
    n = int(seconds * FPS)
    for i in range(n):
        page.evaluate(SEEK_JS, i * STEP_MS)
        png = page.screenshot(clip=clip)
        im = Image.open(io.BytesIO(png)).convert("RGB")
        if im.width > width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        frames.append(im.quantize(colors=128, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG))
    path = os.path.join(OUT, out_name)
    frames[0].save(path, save_all=True, append_images=frames[1:],
                   duration=STEP_MS, loop=0, optimize=True)
    print(out_name, f"{os.path.getsize(path)/1024/1024:.2f} MB", f"{len(frames)}f")


def box_of(page, selector, index=0):
    b = page.locator(selector).nth(index).bounding_box()
    return {"x": b["x"], "y": b["y"], "width": b["width"], "height": b["height"]}


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1200, "height": 2000}, device_scale_factor=1)
    page.goto(URL, wait_until="networkidle")
    page.wait_for_timeout(500)
    page.evaluate(PAUSE_JS)

    # 1) ヒーロー: タイトル + ローディングセクション先頭2行
    grid1 = box_of(page, ".grid", 0)
    hero = {"x": 0, "y": 0, "width": 1200, "height": min(grid1["y"] + 660, 2000)}
    grab(page, hero, 3.6, "demo-hero.gif")

    # 2) フィードバック系: 「できた！」グリッド（タップ再生系を頭から再生）
    page.evaluate("document.querySelectorAll('.scene')[1].scrollIntoView()")
    page.wait_for_timeout(200)
    page.evaluate(PAUSE_JS)
    grid2 = box_of(page, ".grid", 1)
    grab(page, {"x": grid2["x"], "y": grid2["y"], "width": grid2["width"],
                "height": min(grid2["height"], 660)}, 3.0, "demo-dekita.gif")

    # 3) エラー系グリッド
    grid3 = box_of(page, ".grid", 2)
    grab(page, {"x": grid3["x"], "y": grid3["y"], "width": grid3["width"],
                "height": min(grid3["height"], 330)}, 2.4, "demo-otto.gif")

    # 4) 全画面モード（星空）: UIが隠れた状態で撮る
    page.evaluate("document.querySelector('.card[data-fs=\"yozora\"] .b-fs').click()")
    page.wait_for_timeout(300)
    page.evaluate("document.getElementById('fs').classList.add('hide-ui')")
    page.evaluate(PAUSE_JS)
    grab(page, {"x": 0, "y": 0, "width": 1200, "height": 700}, 3.2, "demo-zengamen.gif")

    browser.close()
print("done")
