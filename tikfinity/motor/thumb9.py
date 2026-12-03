from PIL import Image, ImageDraw
from engine import font, source, background, ACC, ACC2, TXT, rounded_mask
W,H=1280,720
bg=background(W,H).crop((100,80,100+W,80+H)).copy()
src=source("1793722010486_image.png").crop((560,560,1500,1150)).resize((440,276))
card=Image.new("RGBA",(460,296),(0,0,0,0))
card.paste(src,(10,10),rounded_mask(440,276,24))
ImageDraw.Draw(card).rounded_rectangle((10,10,449,285),24,outline=ACC2+(255,),width=7)
card=card.rotate(4,expand=True,resample=Image.BICUBIC)
bg.paste(card,(790,230),card)
d=ImageDraw.Draw(bg)
bf=font("black",40);t="TIKFINITY 2026"
d.rounded_rectangle((60,50,60+bf.getlength(t)+40,110),18,fill=ACC);d.text((80,56),t,font=bf,fill="white")
st=lambda xy,s,f,c:d.text(xy,s,font=f,fill=c,stroke_width=8,stroke_fill=(8,8,12))
st((55,125),"ANTES DE",font("title",120),TXT)
st((55,265),"TU LIVE",font("title",130),ACC2)
st((60,440),"6 PASOS QUE NO FALLAN",font("title",52),TXT)
for k,y in enumerate([540,590]):
    pass
d.text((62,630),"MISTER DI",font=font("black",36),fill=(200,204,216))
bg.save("/home/claude/out/miniatura_checklist.jpg",quality=92)
print(source("1793722010486_image.png").size)
