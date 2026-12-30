"""README의 스윔레인 그림을 발표 자료 PDF에서 다시 뽑는다. 발표 자료의 스윔레인을 고친 뒤 실행한다.

python tools/readme_swimlane.py PDF 쪽번호 결과.webp   (pdftoppm과 Playwright Chromium 필요)
예: python tools/readme_swimlane.py ~/itoc/docs/presentation/PIOC.pdf 4 ~/itoc/docs/screenshots/swimlane-ai.webp
"""
import base64
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

# 위 5%(쪽 번호)와 아래 2%(여백)를 자른다.
JS = """async d => {
  const im = await createImageBitmap(new Blob([Uint8Array.from(atob(d), c => c.charCodeAt(0))])), top = Math.round(im.height * .05)
  const c = Object.assign(document.createElement('canvas'), {width: im.width, height: im.height - top - Math.round(im.height * .02)})
  c.getContext('2d').drawImage(im, 0, -top)
  return c.toDataURL('image/webp', .82).split(',')[1]
}"""

pdf, number, out = sys.argv[1:]
png = subprocess.run(["pdftoppm", "-f", number, "-l", number, "-scale-to-x", "2000", "-scale-to-y", "-1", "-png", pdf], capture_output=True, check=True).stdout
with sync_playwright() as p:
    browser = p.chromium.launch()
    Path(out).write_bytes(base64.b64decode(browser.new_page().evaluate(JS, base64.b64encode(png).decode())))
    browser.close()
