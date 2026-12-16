"""Duo Bloxyy · 2026-12-16 18:00 · Misterios (resueltos) · SOLO TEXTO + MISTERIO
Fuente: Roblox Help Center "How can I stay safe while using voice chat?" (en.help.roblox.com/hc/articles/5704050147604):
"For moderation and safety purposes, Roblox may record voice audio anywhere on the platform"; si no se reporta ni se detecta
una infracción de las Normas de la comunidad, "recordings are deleted after 7 days"; se usan para revisar reportes de abuso,
entrenar/evaluar sistemas automáticos de seguridad y medir la seguridad de la plataforma."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO DE ROBLOX", lines=[("¿ROBLOX", "w"), ("GRABA", "r"), ("TU VOZ?", "w")],
         sizes=(150, 200, 150), icon="question", dur=3.6),
    dict(type="alert", lines=[("DICEN QUE", "w"), ("TE ESCUCHAN", "r")], sizes=(120, 140),
         sub="¿ES VERDAD?", dur=3.6),
    dict(type="hook", kicker="LA VERDAD", lines=[("PUEDE GRABAR", "w"), ("EL CHAT", "y"), ("DE VOZ", "y")],
         sizes=(130, 170, 170), icon="chat", dur=4.0, source="Roblox Help Center (chat de voz)"),
    dict(type="stat", value=7, suffix=" DÍAS", label="Y SE BORRA", sub="si nadie reporta ni se rompen las reglas",
         dur=4.2, source="Roblox Help Center"),
    dict(type="list", title="¿PARA QUÉ?", items=["REVISAR REPORTES", "DETECTAR ABUSOS", "CUIDAR LA SEGURIDAD"],
         icons=["check", "alert", "lock"], step=0.8, dur=4.8, source="Roblox Help Center"),
    dict(type="question", q=["¿USÁS EL", "CHAT DE VOZ?"], options=["SÍ", "NO"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="roblox-graba-tu-voz", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
