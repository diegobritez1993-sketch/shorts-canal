from PIL import Image, ImageDraw
from engine import font, source, background, ACC, ACC2, TXT, rounded_mask
W,H=1280,720
bg=background(W,H).crop((60,120,60+W,120+H)).copy()
s=source("1793722140819_image.png"); sw,sh=s.size
# recorte: "Conexión con OBS" + texto de escenas
src=s.crop((int(352*2),int((262-84)*2),int(772*2),int((444-84)*2))).resize((600,260),Image.LANCZOS)
card=Image.new("RGBA",(620,280),(0,0,0,0))
card.paste(src,(10,10),rounded_mask(600,260,24))
ImageDraw.Draw(card).rounded_rectangle((10,10,609,269),24,outline=ACC2+(255,),width=7)
card=card.rotate(4,expand=True,resample=Image.BICUBIC)
bg.paste(card,(630,390),card)
d=ImageDraw.Draw(bg)
bf=font("black",40);t="TIKFINITY + OBS"
d.rounded_rectangle((60,46,60+bf.getlength(t)+40,106),18,fill=ACC);d.text((80,52),t,font=bf,fill="white")
st=lambda xy,s,f,c:d.text(xy,s,font=f,fill=c,stroke_width=8,stroke_fill=(8,8,12))
st((55,118),"LIVE AUTOMÁTICO",font("title",118),ACC2)
st((55,268),"UN REGALO",font("title",88),TXT)
st((55,378),"CAMBIA",font("title",88),TXT)
st((55,488),"LA ESCENA",font("title",88),TXT)
d.text((62,640),"MISTER DI",font=font("black",36),fill=(200,204,216))
bg.save("/home/claude/out/miniatura_live_automatico.jpg",quality=92)
