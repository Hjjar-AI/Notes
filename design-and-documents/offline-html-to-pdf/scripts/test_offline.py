#!/usr/bin/env python3
"""Open the HTML with ALL http(s) requests blocked, fill fields, click things,
press the generate button and save the downloaded PDF.
Usage: test_offline.py page.html --fill id=value ... --click "css" ... --go "#go" --pdf out.pdf
Needs: pip install playwright && playwright install chromium
"""
import argparse, os
from playwright.sync_api import sync_playwright

a = argparse.ArgumentParser()
a.add_argument("html"); a.add_argument("--fill", action="append", default=[])
a.add_argument("--click", action="append", default=[]); a.add_argument("--go", required=True)
a.add_argument("--pdf", default="out.pdf"); a.add_argument("--timeout", type=int, default=90000)
a = a.parse_args()
blocked = []
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(accept_downloads=True, viewport={"width": 420, "height": 800})
    def gate(r):
        if r.request.url.startswith("http"):
            blocked.append(r.request.url); r.abort()
        else:
            r.continue_()
    pg.route("**/*", gate)
    pg.goto("file://" + os.path.abspath(a.html))
    for f in a.fill:
        k, v = f.split("=", 1); pg.fill("#" + k, v)
    for sel in a.click:
        for el in pg.query_selector_all(sel): el.click()
    with pg.expect_download(timeout=a.timeout) as d:
        pg.click(a.go)
    d.value.save_as(a.pdf)
    print("saved", a.pdf, "| blocked network requests:", len(blocked))
    for u in blocked[:5]: print("  tried:", u)
    b.close()
