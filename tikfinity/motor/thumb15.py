from PIL import Image, ImageDraw
from engine import font, source, background, ACC, ACC2, TXT, rounded_mask
W,H=1280,720
bg=background(W,H).crop((60,120,60+W,120+H)).copy()
s=source("inicio2.png")
# recorte: Acceso Rápido (3 interruptores)
src=s.crop((int(352*2),int((196-84)*2),int(1000*2),int((370-84)*2))).resize((520,279),Image.LANCZOS)
card=Image.new("RGBA",(540,299),(0,0,0,0))
card.paste(src,(10,10),rounded_mask(520,279,24))
ImageDraw.Draw(card).rounded_rectangle((10,10,529,288),24,outline=ACC2+(255,),width=7)
card=card.rotate(-4,expand=True,resample=Image.BICUBIC)
bg.paste(card,(720,385),card)
d=ImageDraw.Draw(bg)
bf=font("black",40);t="TIKFINITY"
d.rounded_rectangle((60,46,60+bf.getlength(t)+40,106),18,fill=ACC);d.text((80,52),t,font=bf,fill="white")
st=lambda xy,s,f,c:d.text(xy,s,font=f,fill=c,stroke_width=8,stroke_fill=(8,8,12))
st((55,118),"¿SE DESCONTROLA",font("title",104),ACC2)
st((55,258),"TU LIVE?",font("title",104),ACC2)
st((55,408),"6 CONTROLES",font("title",80),TXT)
st((55,508),"DE EMERGENCIA",font("title",80),TXT)
d.text((62,640),"MISTER DI",font=font("black",36),fill=(200,204,216))
bg.save("/home/claude/out/miniatura_control_en_vivo.jpg",quality=92)
