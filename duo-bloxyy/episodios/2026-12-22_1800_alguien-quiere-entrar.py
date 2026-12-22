"""Duo Bloxyy · 2026-12-22 18:00 · Misterios (resueltos) · SOLO TEXTO + MISTERIO
Fuentes: Roblox DevForum "Introducing 2-step verification with a second device" (12/6/2024): los inicios de sesión
sospechosos se frenan con un aviso en un celular o tablet donde ya tenés la cuenta abierta, aunque no tengas activada
la verificación en 2 pasos; el aviso muestra tipo de dispositivo, región, IP y fecha/hora; aprobás o rechazás.
Roblox Help "Adding 2-Step Verification" (art. 212459863): Configuración → Seguridad; métodos email, app
autenticadora, llave de seguridad; si no fuiste vos, rechazá y cambiá la contraseña; códigos de respaldo."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO RESUELTO", lines=[("¿ALGUIEN QUIERE", "w"), ("ENTRAR A", "w"), ("TU CUENTA?", "r")],
         sizes=(130, 150, 170), icon="ghost", dur=3.6),
    dict(type="hook", kicker="TE LLEGA UN AVISO", lines=[("«¿SOS VOS EL QUE", "w"), ("ESTÁ ENTRANDO?»", "y")],
         sizes=(110, 130), icon="alert", dur=4.0, source="Roblox DevForum, 12/6/2024"),
    dict(type="list", title="EL AVISO TE MUESTRA", items=["QUÉ DISPOSITIVO", "DESDE QUÉ REGIÓN", "FECHA Y HORA"],
         icons=["cube", "question", "clock"], step=0.8, dur=4.4, source="Roblox DevForum, 12/6/2024"),
    dict(type="change", name="LA VERDAD", label="DESDE JUNIO DE 2024", before="¿UN FANTASMA?", after="ES ROBLOX", up=True,
         note="frena los inicios de sesión sospechosos", dur=4.6, source="Roblox DevForum, 12/6/2024"),
    dict(type="alert", lines=[("¿NO FUISTE VOS?", "w"), ("RECHAZALO", "r")], sizes=(120, 160), sub="y cambiá tu contraseña",
         dur=4.0, source="Roblox Help (verificación en 2 pasos)"),
    dict(type="list", title="BLINDALA HOY", items=["CONFIGURACIÓN", "SEGURIDAD", "VERIFICACIÓN EN 2 PASOS"],
         icons=["lock", "lock", "check"], step=0.7, dur=4.0, source="Roblox Help (art. 212459863)"),
    dict(type="outro", dur=3.0),
], title="alguien-quiere-entrar", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
