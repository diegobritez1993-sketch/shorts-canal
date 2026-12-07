from PIL import Image, ImageDraw
from engine import font, source, background, ACC, ACC2, TXT, rounded_mask
W,H=1280,720
bg=background(W,H).crop((100,80,100+W,80+H)).copy()
src=source("1793722086379_image.png").crop((0,200,700,640)).resize((440,276))
card=Image.new("RGBA",(460,296),(0,0,0,0))
card.paste(src,(10,10),rounded_mask(440,276,24))
ImageDraw.Draw(card).rounded_rectangle((10,10,449,285),24,outline=ACC2+(255,),width=7)
card=card.rotate(4,expand=True,resample=Image.BICUBIC)
bg.paste(card,(820,250),card)
d=ImageDraw.Draw(bg)
bf=font("black",40);t="PRINCIPIANTES"
d.rounded_rectangle((60,50,60+bf.getlength(t)+40,110),18,fill=ACC);d.text((80,56),t,font=bf,fill="white")
st=lambda xy,s,f,c:d.text(xy,s,font=f,fill=c,stroke_width=8,stroke_fill=(8,8,12))
st((55,125),"EL MENÚ",font("title",120),TXT)
st((55,265),"EXPLICADO",font("title",118),ACC2)
st((60,440),"DÓNDE ESTÁ CADA COSA",font("title",52),TXT)
for k,y in enumerate([540,590]):
    pass
d.text((62,630),"MISTER DI",font=font("black",36),fill=(200,204,216))
bg.save("/home/claude/out/miniatura_menu.jpg",quality=92)
print(source("1793722010486_image.png").size)
