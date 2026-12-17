"""Requires Chromium, Pillow and Playwright."""
from pathlib import Path
from tempfile import TemporaryDirectory
from PIL import Image
from playwright.sync_api import sync_playwright
import os, re, subprocess, random
with TemporaryDirectory() as tmp, sync_playwright() as p:
    tmp=Path(tmp)
    r=random.Random(17)
    img=Image.new("RGBA",(13,7)); img.putdata([tuple(r.randrange(256) for _ in range(4)) for _ in range(91)])
    img.save(tmp/"alpha.png")
    rgb=Image.new("RGB",(36,21),"#264742")
    for x in range(10,28):
        for y in range(3,18):
            rgb.putpixel((x,y),(233, 207, 145))
    for fmt in ("PNG","JPEG","WEBP","BMP","GIF"):
        rgb.save(tmp/f"sample.{fmt.lower()}",format=fmt)
    browser=p.chromium.launch(executable_path=os.environ.get("CHROMIUM","/usr/bin/chromium"),args=["--no-sandbox","--disable-gpu"])
    page=browser.new_page(viewport={"width":390,"height":844},accept_downloads=True)
    errors=[]
    page.on("pageerror",lambda error: errors.append(str(error)))
    page.goto((Path(__file__).resolve().parent/"index.html").as_uri())
    for f in [*tmp.glob("sample.*"),tmp/"alpha.png"]:
        page.locator("#file").set_input_files(str(f))
        page.locator("#run").click()
        page.wait_for_function("!document.querySelector('[data-type=svg]').disabled")
        s=page.locator("#status").inner_text()
        print(f.name,s)
        assert "100%" in s
    page.locator("#sample").click()
    page.locator("#run").click()
    page.wait_for_function("!document.querySelector('[data-type=svg]').disabled")
    for mode in ("exact","smooth"):
        page.locator("#mode").select_option(mode)
        page.locator("#run").click()
        page.wait_for_function("!document.querySelector('[data-type=svg]').disabled")
        print(mode,page.locator("#status").inner_text())
        if mode=="smooth": assert float(page.locator("#status").inner_text().split("%")[0])>90
        for ext in ("svg","pdf","eps"):
            with page.expect_download() as d:
                page.locator(f"[data-type={ext}]").click()
            f=tmp/f"{mode}.{ext}"; d.value.save_as(f)
            raw=f.read_bytes()
            if ext=="svg": assert b"<path" in raw and b"<image" not in raw
            elif ext=="pdf":
                assert b"/Subtype /Image" not in raw and re.search(rb" rg\n",raw)
                subprocess.run(["pdftoppm","-scale-to","400","-singlefile","-png",str(f),str(tmp/f"{mode}-pdf")],check=True)
            else:
                assert b"curveto" in raw or b"lineto" in raw
                subprocess.run(["gs","-q","-dSAFER","-dBATCH","-dNOPAUSE","-sDEVICE=png16m","-dEPSCrop","-sOutputFile="+str(tmp/f"{mode}-eps.png"),str(f)],check=True)
    page.locator("#lang").click()
    assert page.locator("html").get_attribute("dir")=="rtl"
    assert "بكسلات" in page.locator("#status").inner_text()
    assert page.locator("#result").is_visible()
    page.locator("#lang").click()
    assert page.locator("html").get_attribute("lang")=="en"
    assert not errors,errors
    assert page.evaluate("document.documentElement.scrollWidth===innerWidth"), page.evaluate("Array.from(document.querySelectorAll('*')).map(e=>[e.tagName,e.id,e.getBoundingClientRect().right]).filter(a=>a[2]>innerWidth+1).slice(0,15)")
    print("Browser tests passed")
