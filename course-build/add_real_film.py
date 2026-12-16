# Adds a de-identified patient radiograph to a film in the radiograph drill (job 42).
#   python3 course-build/add_real_film.py x03 ~/Downloads/internal-resorption.jpg "Upper incisor with an oval widening of the canal in the mid-root." --checked-for-names
#   python3 course-build/add_real_film.py x03 --remove
# The image becomes citation-trainer/img/films/real/<film>.webp (at most 900 x 1200, under 170 KB,
# with no EXIF or other metadata) and visuals.json films.<film>.real points to it. The drill then
# shows a "Real film" layer next to the drawing. Needs Pillow. DICOM files must be exported to
# JPEG or PNG first. The script cannot see names, dates or chart numbers burned into the picture,
# so it refuses to run until you pass --checked-for-names after looking yourself.
import io, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIS = os.path.join(ROOT, 'citation-trainer', 'visuals.json')
LIMIT = 170_000

def main(a):
    if len(a) < 2: sys.exit(open(__file__).read().split('import')[0])
    fid = a[0]
    vis = json.load(open(VIS))
    xray = {x['id'] for x in json.load(open(os.path.join(ROOT, 'citation-trainer', 'xray.json')))}
    if fid not in xray or fid not in vis['films']: sys.exit(f'{fid} is not a film in xray.json')
    out = os.path.join(ROOT, 'citation-trainer', 'img', 'films', 'real', fid + '.webp')
    if a[1] == '--remove':
        vis['films'][fid].pop('real', None)
        if os.path.exists(out): os.remove(out)
        save(vis); print('removed the real film from', fid); return
    if len(a) < 3 or a[2].startswith('--'): sys.exit('Give the alt text (what the film shows) after the file.')
    src, alt = a[1], a[2].strip()
    if '--checked-for-names' not in a:
        sys.exit('Check the picture for names, dates of birth, chart numbers, clinic names or dates, '
                 'crop them out, then run again with --checked-for-names.')
    if src.lower().endswith('.dcm'): sys.exit('Export the DICOM file to JPEG or PNG first.')
    from PIL import Image, ImageOps
    im = ImageOps.exif_transpose(Image.open(src)).convert('L')
    im.thumbnail((900, 1200))
    for q in (82, 74, 66, 58, 50, 42):
        buf = io.BytesIO(); im.save(buf, 'WEBP', quality=q, method=6)  # no exif= or xmp=: nothing carried over
        if buf.tell() < LIMIT: break
    else: sys.exit('Could not get the film under 170 KB; crop it closer and try again.')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'wb').write(buf.getvalue())
    vis['films'][fid]['real'] = dict(src=f'img/films/real/{fid}.webp', w=im.width, h=im.height,
                                     alt=alt if alt.endswith('.') else alt + '.')
    save(vis)
    print(f'{fid}: {im.width}x{im.height}, {buf.tell()} bytes, quality {q}')

def save(vis):
    with open(VIS, 'w') as f: json.dump(vis, f, indent=2, ensure_ascii=False)

if __name__ == '__main__': main(sys.argv[1:])
