#!/usr/bin/env python3
"""Downloads the three chapter photos, grades them (warm brown / antique beige / light gold),
resizes to 1600 px and writes assets/conservation.webp, assets/digitization.webp, assets/extraction.webp.
Usage:  pip install pillow   then   python get_images.py
Offline: put the 3 originals in ./raw/ as conservation.png, digitization.png, extraction.png and run:  python get_images.py --local"""
import sys, io, urllib.request
from pathlib import Path
from PIL import Image, ImageEnhance, ImageChops
B="https://d8j0ntlcm91z4.cloudfront.net/user_3DuwhaYObIMBb21vtk0jH8eQZ8U/"
SRC={"conservation":"hf_20261218_113029_f648e86b-0644-4677-990b-19d91dd48574.png",
     "digitization":"hf_20261218_113113_e902f618-e575-49ed-814c-1eaa1d6b941d.png",
     "extraction":"hf_20261218_113150_7b0c179a-5d57-4a7a-9e3a-4c11e15e3362.png"}
def grade(im):
    im=im.convert("RGB"); r,g,b=im.split()
    im=Image.merge("RGB",(r.point(lambda v:min(255,int(v*1.04))),g,b.point(lambda v:int(v*.93))))   # warm
    im=ImageEnhance.Color(im).enhance(.94); im=ImageEnhance.Contrast(im).enhance(1.03)
    v=Image.radial_gradient("L").resize(im.size)                                                  # soft vignette
    v=v.point(lambda x:int(255-max(0,x-110)*.55)).convert("RGB")
    return ImageChops.multiply(im,v)
out=Path(__file__).parent/"assets"; out.mkdir(exist_ok=True)
for name,f in SRC.items():
    data=(Path("raw")/f"{name}.png").read_bytes() if "--local" in sys.argv else urllib.request.urlopen(B+f,timeout=60).read()
    im=Image.open(io.BytesIO(data)); im.thumbnail((1600,1600),Image.LANCZOS)
    grade(im).save(out/f"{name}.webp","WEBP",quality=82,method=6); print("ok",name,im.size)
