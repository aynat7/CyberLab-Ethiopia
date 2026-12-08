import glob, re, hashlib, urllib.request, os, sys
sys.path.append('backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
import django
django.setup()

from courses.models import Course, Category
from labs.models import Lab
from quizzes.models import Quiz

os.makedirs('frontend/static/images/stitch', exist_ok=True)
seen = {}
for f in sorted(glob.glob('stitch_cyberlab_ethiopia_ui_ux_platform/*/code.html')):
    with open(f, 'r', encoding='utf-8') as fp:
        txt = fp.read()
    for m in re.finditer(r'src="(https://lh3[^"]+)"', txt):
        url = m.group(1)
        h = hashlib.md5(url.encode()).hexdigest()[:8]
        if h not in seen:
            seen[h] = url
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req, timeout=10) as r:
                    data = r.read()
                    ct = r.headers.get('Content-Type', '')
                    ext = '.png' if 'png' in ct else '.jpg'
                    out = f'frontend/static/images/stitch/course_{h}{ext}'
                    with open(out, 'wb') as outf:
                        outf.write(data)
                print('Downloaded', h, ct, len(data), '->', out)
            except Exception as e:
                print('Failed', h, e)

print("\n--- DB SUMMARY ---")
print("Categories:", [(c.name, c.slug) for c in Category.objects.all()])
print("Courses:", [(c.id, c.title, c.slug, c.category.slug if c.category else None) for c in Course.objects.all()])
print("Labs:", [(l.id, l.title, l.slug, l.category) for l in Lab.objects.all()])
print("Quizzes:", [(q.id, q.title, q.course.slug) for q in Quiz.objects.all()])
