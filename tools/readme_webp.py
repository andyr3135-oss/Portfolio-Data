"""README가 쓰는 WebP를 같은 이름의 PNG에서 다시 만든다. 화면 PNG를 새로 찍은 뒤 실행한다.

python tools/readme_webp.py 저장소폴더 [저장소폴더 ...]   (Playwright Chromium 필요)
"""
import base64
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

JS = """async d => {
  const im = await createImageBitmap(new Blob([Uint8Array.from(atob(d), c => c.charCodeAt(0))])), k = Math.min(1, 1600 / im.width)
  const c = Object.assign(document.createElement('canvas'), {width: Math.round(im.width * k), height: Math.round(im.height * k)})
  c.getContext('2d').drawImage(im, 0, 0, c.width, c.height)
  return c.toDataURL('image/webp', 0.86).split(',')[1]
}"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    for repo in map(Path, sys.argv[1:]):
        for name in re.findall(r'<img src="(docs/[^"]+\.webp)"', (repo / "README.md").read_text()):
            png = (repo / name).with_suffix(".png")
            if png.exists():
                (repo / name).write_bytes(base64.b64decode(page.evaluate(JS, base64.b64encode(png.read_bytes()).decode())))
                print(name)
    browser.close()
