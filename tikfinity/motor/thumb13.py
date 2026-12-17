from PIL import Image, ImageDraw
from engine import font, source, background, ACC, ACC2, TXT, rounded_mask
W,H=1280,720
bg=background(W,H).crop((60,120,60+W,120+H)).copy()
s=source("1793722189452_image.png"); print(s.size)
sw,sh=s.size
src=s.crop((int(sw*0.36),int(sh*0.50),int(sw*0.97),int(sh*0.92))).resize((460,300))
card=Image.new("RGBA",(480,320),(0,0,0,0))
card.paste(src,(10,10),rounded_mask(460,300,24))
ImageDraw.Draw(card).rounded_rectangle((10,10,469,309),24,outline=ACC2+(255,),width=7)
card=card.rotate(-5,expand=True,resample=Image.BICUBIC)
bg.paste(card,(735,250),card)
d=ImageDraw.Draw(bg)
bf=font("black",40);t="TIKFINITY"
d.rounded_rectangle((60,50,60+bf.getlength(t)+40,110),18,fill=ACC);d.text((80,56),t,font=bf,fill="white")
st=lambda xy,s,f,c:d.text(xy,s,font=f,fill=c,stroke_width=8,stroke_fill=(8,8,12))
st((55,125),"+ MINECRAFT",font("title",112),ACC2)
st((55,265),"TU PÚBLICO",font("title",96),TXT)
st((55,380),"JUEGA",font("title",96),TXT)
st((60,520),"GUÍA COMPLETA 2026",font("title",50),TXT)
d.text((62,630),"MISTER DI",font=font("black",36),fill=(200,204,216))
bg.save("/home/claude/out/miniatura_minecraft.jpg",quality=92)
