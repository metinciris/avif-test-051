from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import hashlib,shutil,os, time, json, math, xml.etree.ElementTree as ET
src=Path('source')
dst=Path('site/q70')
def convert(p):
    q=dst/p.relative_to(src).with_suffix('.avif')
    q.parent.mkdir(exist_ok=True,parents=True)
    with Image.open(p) as im:
        if im.format!='JPEG': raise ValueError(p)
        rgb=im.convert('RGB')
        rgb.info.clear()
        rgb.save(q,'AVIF',quality=70,speed=3,subsampling='4:4:4',max_threads=1)
    with Image.open(q) as check:
        check.load()
        if check.size!=rgb.size or check.format!='AVIF': raise ValueError(q)
    return p.stat().st_size,q.stat().st_size
def main():
    t=time.monotonic()
    doc=ET.parse(src/'slide.dzi')
    root=doc.getroot()
    size=root.find('{*}Size')
    w,h=int(size.get('Width')),int(size.get('Height'))
    if (w,h,root.get('TileSize'),root.get('Overlap'),root.get('Format'))!=(29952,27456,'254','1','jpeg'): raise ValueError('DZI')
    paths=[]
    for z in range(16):
        scale=254*2**(15-z)
        for x in range(math.ceil(w/scale)):
            for y in range(math.ceil(h/scale)):
                paths.append(src/f'slide_files/{z}/{x}_{y}.jpeg')
    if set(paths)!=set((src/'slide_files').rglob('*.jpeg')): raise ValueError('Karo listesi DZI ile uyumsuz')
    # Blank tiles often repeat exactly. Encode identical inputs only once.
    unique={}
    copies=[]
    for p in paths:
        key=hashlib.sha256(p.read_bytes()).digest()
        if key in unique: copies.append((unique[key],p))
        else: unique[key]=p
    print(f'{len(paths)} tiles, {len(unique)} distinct',flush=True)
    a=b=0
    with ProcessPoolExecutor(max_workers=min(4,os.cpu_count() or 2)) as pool:
        for i,(j,v) in enumerate(pool.map(convert,unique.values(),chunksize=8),1):
            a+=j
            b+=v
            if i%250==0: print(f'{i}/{len(unique)} | {time.monotonic()-t:.0f} s',flush=True)
    for previous,p in copies:
        q=dst/p.relative_to(src).with_suffix('.avif')
        q.parent.mkdir(exist_ok=True,parents=True)
        shutil.copyfile(dst/previous.relative_to(src).with_suffix('.avif'),q)
        a+=p.stat().st_size
        b+=q.stat().st_size
    if len(list(dst.rglob('*.avif')))!=len(paths): raise ValueError('AVIF count')
    ET.register_namespace('', 'http://schemas.microsoft.com/deepzoom/2008')
    root.set('Format','avif')
    doc.write(dst/'slide.dzi',encoding='utf-8',xml_declaration=True,default_namespace=None)
    stats=dict(count=len(paths),jpeg=a,avif=b,seconds=round(time.monotonic()-t))
    print(stats)
    (dst/'stats.json').write_text(json.dumps(stats))
    old=json.loads(Path('site/stats.json').read_text())
    if (old['count'],old['jpeg'],old['avif'])!=(len(paths),a,40109305): raise ValueError('Q40 source mismatch')
    Path('site/index.html').write_bytes(Path('compare.html').read_bytes())
    (dst/'.nojekyll').touch()
if __name__=='__main__': main()
