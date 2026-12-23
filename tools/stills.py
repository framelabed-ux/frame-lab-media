"""Sahneden belirli anların karelerini alır: python3 tools/stills.py sahne.html cikti_oneki 0,2.5,10 [--w 1080 --h 1920] [--js "..."]"""
import asyncio, sys, os, argparse
ap = argparse.ArgumentParser(); ap.add_argument("page"); ap.add_argument("out"); ap.add_argument("times")
ap.add_argument("--w", type=int, default=1080); ap.add_argument("--h", type=int, default=1920); ap.add_argument("--js", default="")
a = ap.parse_args()
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
        pg = await b.new_page(viewport={"width": a.w, "height": a.h}); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("file://" + os.path.abspath(a.page)); await pg.wait_for_timeout(800)
        for i, t in enumerate(float(x) for x in a.times.split(",")):
            await pg.evaluate(f"window.render({t})")
            if a.js: await pg.evaluate(a.js)
            await pg.screenshot(path=f"{a.out}_{i}.jpg", type="jpeg", quality=88)
        if errs: print("SAYFA HATASI:", errs)
        await b.close()
asyncio.run(main())
