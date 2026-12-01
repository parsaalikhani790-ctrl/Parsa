from PIL import Image
from pathlib import Path
import shutil, zipfile
root=Path('/mnt/data/golda_work')
img=root/'images'; img.mkdir(exist_ok=True)
# Create a clean transparent gold logo by removing the generated black matte.
logo=Image.open('/mnt/data/golda_assets/a_clean_logo_graphic_on_a_transparent_background.png').convert('RGBA')
pix=logo.load(); w,h=logo.size
for y in range(h):
    for x in range(w):
        r,g,b,a=pix[x,y]
        # remove near-black matte, retaining gold highlights and soft antialiasing
        lum=max(r,g,b)
        if lum < 28:
            na=0
        elif lum < 78:
            na=int((lum-28)/(78-28)*a)
        else:
            na=a
        pix[x,y]=(r,g,b,na)
bbox=logo.getbbox()
if bbox: logo=logo.crop(bbox)
logo.save(img/'golda-organic-logo.png', optimize=True)
# Brand wood texture and user-supplied hero photograph
shutil.copy2('/mnt/data/golda_assets/a_close_up_rustic_wooden_background_scene_a_dark.png', img/'wood-header.png')
shutil.copy2('/mnt/data/spices-nature-hero.webp', img/'spices-nature-hero.webp')
# Keep site header consistent across all pages, with natural walnut texture and glass overlay.
css='''\n\n/* GOLDA brand header + supplied spice hero image */\n.site-header{\n  background:linear-gradient(180deg,rgba(12,6,2,.34),rgba(8,4,1,.72)),url("images/wood-header.png") center 48%/cover;\n  border-bottom:1px solid rgba(236,190,91,.8);\n  box-shadow:0 10px 32px #000b;\n}\n.header-top{\n  background:linear-gradient(90deg,rgba(10,5,2,.62),rgba(46,23,7,.28),rgba(10,5,2,.62)),url("images/wood-header.png") center 45%/cover;\n  border-bottom:1px solid rgba(230,185,91,.28);\n}\n.header-main{\n  background:linear-gradient(180deg,rgba(20,10,3,.30),rgba(5,3,1,.60)),url("images/wood-header.png") center 58%/cover;\n  backdrop-filter:blur(8px) saturate(125%);\n  -webkit-backdrop-filter:blur(8px) saturate(125%);\n}\n.brand img{width:clamp(190px,18vw,265px);max-height:82px;object-fit:contain;filter:drop-shadow(0 2px 5px #000) drop-shadow(0 0 9px rgba(255,196,75,.22))}\n.hero{\n  direction:rtl;\n  grid-template-columns:minmax(0,1fr) minmax(0,1fr);\n  background-image:linear-gradient(270deg,rgba(3,3,2,.84) 0%,rgba(3,3,2,.58) 28%,rgba(3,3,2,.10) 58%,rgba(3,3,2,.02) 100%),linear-gradient(0deg,rgba(4,3,1,.22),transparent 42%),url("images/spices-nature-hero.webp");\n  background-position:center,center,center 57%;\n  background-size:cover,cover,cover;\n  background-repeat:no-repeat;\n}\n.hero-copy{grid-column:1;direction:rtl;text-align:right;margin-right:0;margin-left:auto}\n.hero-mark{justify-content:flex-start}\n@media(max-width:760px){\n .header-main{background:linear-gradient(180deg,rgba(20,10,3,.42),rgba(5,3,1,.70)),url("images/wood-header.png") center/cover}\n .brand img{width:clamp(130px,34vw,180px);max-height:62px}\n .hero{direction:rtl;grid-template-columns:1fr;background-position:center,center,53% center;background-size:cover,cover,cover;min-height:390px}\n .hero-copy{grid-column:1;max-width:78%;text-align:right;margin-right:0;margin-left:auto}\n .hero-mark{justify-content:flex-start}\n}\n'''
with open(root/'styles.css','a',encoding='utf-8') as f: f.write(css)
# Add a short note documenting the new image assets and editing workflow.
readme=root/'README_FA.txt'
with open(readme,'a',encoding='utf-8') as f:
    f.write('\n\nبه‌روزرسانی هویت بصری: هدر سایت از بافت چوب گردویی اختصاصی استفاده می‌کند؛ لوگوی کامل GOLDA ORGANIC با پس‌زمینه شفاف در هدر قرار دارد؛ تصویر spices-nature-hero.webp تصویر اصلی بخش بالای صفحه خانه است. برای تغییر این تصاویر، فایل‌های images/golda-organic-logo.png، images/wood-header.png و images/spices-nature-hero.webp را جایگزین کنید.\n')
# Package site
out=Path('/mnt/data/GOLDA_ORGANIC_Website_Wood_Header_Hero_Update.zip')
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in sorted(root.rglob('*')):
        if p.is_file() and p.name!='update_site.py':
            z.write(p,p.relative_to(root).as_posix())
print(out, out.stat().st_size)
