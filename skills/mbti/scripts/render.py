"""carousel.html 을 장마다 PNG(1080x1350)로 찍는다.

사용법:
    python render.py <carousel.html> <장 수> [--browser <chrome/edge 경로>]

carousel.html 은 주소 끝 #N 으로 N번째 장만 보이게 만들어져 있어야 한다
(assets/carousel-template.html 참고). 결과는 html 옆에 slide-01.png, slide-02.png ...
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

W, H = 1080, 1350

CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]
NAMES = ["google-chrome", "chromium", "chromium-browser", "chrome", "msedge", "microsoft-edge"]


def find_browser(given):
    if given:
        return given
    for p in CANDIDATES:
        if os.path.exists(p):
            return p
    for n in NAMES:
        p = shutil.which(n)
        if p:
            return p
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("count", type=int)
    ap.add_argument("--browser")
    a = ap.parse_args()

    html = Path(a.html).resolve()
    if not html.exists():
        sys.exit(f"파일 없음: {html}")
    browser = find_browser(a.browser)
    if not browser:
        sys.exit("Chrome/Edge를 못 찾았어. --browser 로 경로를 넘겨 줘.")

    profile = tempfile.mkdtemp(prefix="mbti-render-")
    try:
        for i in range(1, a.count + 1):
            out = html.parent / f"slide-{i:02d}.png"
            if out.exists():
                out.unlink()
            subprocess.run([
                browser, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                "--force-device-scale-factor=1", f"--user-data-dir={profile}",
                f"--window-size={W},{H}", f"--screenshot={out}",
                "--virtual-time-budget=2000",
                f"{html.as_uri()}#{i}",
            ], check=False, capture_output=True, timeout=60)
            if not out.exists():
                sys.exit(f"{i}장 찍기 실패: {browser}")
            print(out)
    finally:
        shutil.rmtree(profile, ignore_errors=True)


if __name__ == "__main__":
    main()
