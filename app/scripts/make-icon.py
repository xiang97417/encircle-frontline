import os
from PIL import Image, ImageDraw
os.makedirs('assets', exist_ok=True)
for name in ['icon.png','adaptive-icon.png','splash.png']:
    img=Image.new('RGB',(1024,1024),(20,26,20)); d=ImageDraw.Draw(img)
    # map grid + encirclement ring + arrow
    for i in range(0,1024,128): d.line([(i,0),(i,1024)],fill=(46,60,42),width=4); d.line([(0,i),(1024,i)],fill=(46,60,42),width=4)
    d.ellipse([300,300,724,724],outline=(255,215,106),width=42)
    d.ellipse([462,462,562,562],fill=(208,74,63))
    d.line([(120,860),(430,560)],fill=(90,160,232),width=54)
    d.polygon([(430,520),(520,610),(400,640)],fill=(90,160,232))
    d.line([(900,180),(640,430)],fill=(255,215,106),width=40)
    img.save('assets/'+name)
print('icons ok')
