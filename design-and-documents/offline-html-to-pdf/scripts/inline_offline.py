#!/usr/bin/env python3
"""Make an HTML tool work offline.
Replaces CDN <script src=...html2canvas|jspdf...> tags with inlined npm builds,
removes Google Fonts <link> tags, injects a base64 @font-face for --font.
Usage: inline_offline.py src.html out.html [--font f.woff2 --family Cairo]
       [--lib html2canvas@1.4.1 --lib jspdf@2.5.1]
"""
import argparse, base64, re, subprocess, tempfile, pathlib

DIST = {"html2canvas": "dist/html2canvas.min.js", "jspdf": "dist/jspdf.umd.min.js"}

def main():
    a = argparse.ArgumentParser()
    a.add_argument("src"); a.add_argument("out")
    a.add_argument("--font"); a.add_argument("--family", default="Cairo")
    a.add_argument("--lib", action="append")
    a = a.parse_args()
    libs = a.lib or ["html2canvas@1.4.1", "jspdf@2.5.1"]
    html = pathlib.Path(a.src).read_text(encoding="utf-8")
    tmp = pathlib.Path(tempfile.mkdtemp())
    subprocess.run(["npm", "init", "-y"], cwd=tmp, capture_output=True, check=True)
    subprocess.run(["npm", "i", *libs, "--silent"], cwd=tmp, check=True)
    for spec in libs:
        name = spec.rsplit("@", 1)[0]
        js = (tmp / "node_modules" / name / DIST[name]).read_text(encoding="utf-8")
        js = re.sub(r"//# sourceMappingURL=.*", "", js).replace("</script", "<\\/script")
        pat = re.compile(r'<script[^>]+src="[^"]*%s[^"]*"[^>]*></script>' % re.escape(name))
        html, n = pat.subn(lambda m: "<script>" + js + "</script>", html, count=1)
        if not n:
            raise SystemExit(f"no <script src> tag for {name} found in {a.src}")
    html = re.sub(r'<link[^>]+fonts\.googleapis\.com[^>]*>\s*', "", html)
    if a.font:
        b64 = base64.b64encode(pathlib.Path(a.font).read_bytes()).decode()
        face = ("@font-face{font-family:%s;font-weight:200 1000;font-style:normal;"
                "src:url(data:font/woff2;base64,%s) format('woff2')}\n" % (a.family, b64))
        html = html.replace("<style>", "<style>\n" + face, 1)
    pathlib.Path(a.out).write_text(html, encoding="utf-8")
    print("wrote", a.out, len(html) // 1024, "KB")

main()
