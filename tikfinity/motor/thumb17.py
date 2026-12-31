from PIL import Image, ImageDraw
from engine import font, source, background, ACC, ACC2, TXT, rounded_mask
W,H=1280,720
bg=background(W,H).crop((60,120,60+W,120+H)).copy()
s=source("1793722108699_image.png")
# recorte: aviso "Tu transmisión está offline"
src=s.crop((int(307*2),int((218-84)*2),int(852*2),int((572-84)*2))).resize((500,325),Image.LANCZOS)
card=Image.new("RGBA",(520,345),(0,0,0,0))
card.paste(src,(10,10),rounded_mask(500,325,24))
ImageDraw.Draw(card).rounded_rectangle((10,10,509,334),24,outline=ACC2+(255,),width=7)
card=card.rotate(-4,expand=True,resample=Image.BICUBIC)
bg.paste(card,(730,250),card)
d=ImageDraw.Draw(bg)
# sello FALSO
sf=font("title",70);t="FALSO"
stamp=Image.new("RGBA",(int(sf.getlength(t))+60,120),(0,0,0,0))
sd=ImageDraw.Draw(stamp);sd.rounded_rectangle((0,0,stamp.size[0]-1,119),20,fill=ACC+(255,));sd.text((30,8),t,font=sf,fill="white")
stamp=stamp.rotate(10,expand=True,resample=Image.BICUBIC);bg.paste(stamp,(1010,170),stamp)
bf=font("black",40);t="TIKFINITY 2027"
d.rounded_rectangle((60,46,60+bf.getlength(t)+40,106),18,fill=ACC);d.text((80,52),t,font=bf,fill="white")
st=lambda xy,s,f,c:d.text(xy,s,font=f,fill=c,stroke_width=8,stroke_fill=(8,8,12))
st((55,128),"6 MITOS",font("title",130),ACC2)
st((55,300),"QUE CREÍAS",font("title",80),TXT)
st((55,400),"DE TIKFINITY",font("title",80),TXT)
d.text((62,640),"MISTER DI",font=font("black",36),fill=(200,204,216))
bg.save("/home/claude/out/miniatura_mitos.jpg",quality=92)
