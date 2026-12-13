# Small preview images (job 119): case list thumbnails and picture quiz start previews.
# Run after adding or changing img/cases/*-pa.webp or img/S*.webp. Needs Pillow.
import glob, os
from PIL import Image
root = os.path.join(os.path.dirname(__file__), '..', 'citation-trainer', 'img')
def make(src, dst, size, q):
    im = Image.open(src).convert('RGB'); im.thumbnail(size)
    os.makedirs(os.path.dirname(dst), exist_ok=True); im.save(dst, 'WEBP', quality=q, method=6)
for f in sorted(glob.glob(os.path.join(root, 'cases', '*-pa.webp'))):
    make(f, os.path.join(root, 'cases', 'thumb', os.path.basename(f).replace('-pa', '')), (480, 360), 70)
for f in sorted(glob.glob(os.path.join(root, 'S*.webp'))):
    make(f, os.path.join(root, 'thumb', os.path.basename(f)), (240, 240), 60)
print('thumbs done')
