from PIL import Image, ImageDraw
from engine import font, source, background, ACC, ACC2, TXT, rounded_mask
W,H=1280,720
bg=background(W,H).crop((100,80,100+W,80+H)).copy()
src=source("galeria.png").crop((140,180,640,960)).resize((360,562))
card=Image.new("RGBA",(380,582),(0,0,0,0))
card.paste(src,(10,10),rounded_mask(360,562,24))
ImageDraw.Draw(card).rounded_rectangle((10,10,369,571),24,outline=ACC2+(255,),width=7)
card=card.rotate(-4,expand=True,resample=Image.BICUBIC)
bg.paste(card,(840,60),card)
d=ImageDraw.Draw(bg)
bf=font("black",40);t="TIKFINITY 2026"
d.rounded_rectangle((60,50,60+bf.getlength(t)+40,110),18,fill=ACC);d.text((80,56),t,font=bf,fill="white")
st=lambda xy,s,f,c:d.text(xy,s,font=f,fill=c,stroke_width=8,stroke_fill=(8,8,12))
st((55,125),"REGALOS",font("title",136),TXT)
st((55,280),"EN PANTALLA",font("title",100),ACC2)
st((60,440),"OBS Y LIVE STUDIO",font("title",56),TXT)
d.text((62,630),"MISTER DI",font=font("black",36),fill=(200,204,216))
bg.save("/home/claude/out/miniatura_superposiciones.jpg",quality=92)
