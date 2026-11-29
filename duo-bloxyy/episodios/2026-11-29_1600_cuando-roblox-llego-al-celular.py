"""Duo Bloxyy · 2026-11-29 16:00 · Historia de Roblox · SOLO TEXTO + MÚSICA
Fuentes: Roblox Wiki (Fandom) "Roblox (mobile app)": la versión de iOS tuvo beta en 2011 y salió al público el
11 de diciembre de 2012 (cita Roblox Blog 11/12/2012); Android en Google Play el 16 de julio de 2014; Amazon App Store
el 30 de octubre de 2014. PocketGamer "When was Roblox made": salió al público el 1/9/2006 (en PC); iOS 2012 y
Android dos años después. (Fecha de consolas no se da exacta: las fuentes no coinciden.)"""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("ROBLOX NO", "w"), ("SIEMPRE ESTUVO", "w"), ("EN TU CELULAR", "y")],
         sizes=(130, 120, 130), icon="question", dur=3.6),
    dict(type="hook", kicker="AL PRINCIPIO", lines=[("SOLO EN", "w"), ("COMPUTADORA", "y"), ("DESDE 2006", "w")],
         sizes=(130, 150, 120), icon="cube", dur=4.0, source="PocketGamer"),
    dict(type="trivia", q=["¿EN QUÉ AÑO LLEGÓ", "AL IPHONE?"], options=["A) 2009", "B) 2012", "C) 2016"],
         answer=1, dur=7.0, source="Roblox Wiki"),
    dict(type="list", title="LA LLEGADA AL CELULAR", items=["2011: PRUEBA BETA", "DIC. 2012: IPHONE Y IPAD", "JUL. 2014: ANDROID", "OCT. 2014: AMAZON"],
         icons=["lock", "star", "check", "check"], step=0.6, dur=5.2, source="Roblox Wiki (Fandom)"),
    dict(type="hook", kicker="EL DATO", lines=[("ANDROID ESPERÓ", "w"), ("CASI", "w"), ("DOS AÑOS MÁS", "y")],
         sizes=(120, 120, 140), icon="clock", dur=4.0, source="Roblox Wiki (Fandom)"),
    dict(type="outro", dur=3.0),
], title="cuando-roblox-llego-al-celular", audio="musica")
if __name__ == "__main__": main(ep)
