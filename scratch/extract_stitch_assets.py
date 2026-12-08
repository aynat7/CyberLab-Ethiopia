import glob, re, hashlib, base64, os

os.makedirs('frontend/static/images/stitch', exist_ok=True)
seen_b64 = {}
seen_urls = {}

for f in sorted(glob.glob('stitch_cyberlab_ethiopia_ui_ux_platform/*/code.html')):
    folder = os.path.basename(os.path.dirname(f))
    with open(f, 'r', encoding='utf-8') as fp:
        txt = fp.read()
    for m in re.finditer(r'src="data:image/png;base64,([^"]+)"', txt):
        b64 = m.group(1)
        h = hashlib.md5(b64.encode()).hexdigest()[:8]
        if h not in seen_b64:
            out = f'frontend/static/images/stitch/stitch_{h}.png'
            with open(out, 'wb') as outf:
                outf.write(base64.b64decode(b64))
            seen_b64[h] = out
        print(f"{folder}: base64 -> {seen_b64[h]} ({os.path.getsize(seen_b64[h])} bytes)")
    for m in re.finditer(r'src="(https://lh3[^"]+)"', txt):
        url = m.group(1)
        h = hashlib.md5(url.encode()).hexdigest()[:8]
        seen_urls.setdefault(h, url)
        print(f"{folder}: url_{h} -> {url[:75]}...")
