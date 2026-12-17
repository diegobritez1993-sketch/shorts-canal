"""Duo Bloxyy · 2026-12-17 16:00 · Secretos (Studio) · SOLO TEXTO + ASMR
Fuente: Roblox Creator Hub, clase Lighting (create.roblox.com/docs/reference/engine/classes/Lighting):
ClockTime = representación numérica (en horas) de la hora del día que usa Lighting; TimeOfDay = la misma hora como texto
de 24 h ("11:00", "21:30"); cambiar uno cambia el otro; la posición del sol y la luna depende de esa hora;
"no cambia durante el juego salvo que la cambie un script"."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("HACÉ DE", "w"), ("NOCHE", "y"), ("TU JUEGO", "w")],
         sizes=(140, 210, 140), icon="clock", dur=3.4),
    dict(type="list", title="EN 3 PASOS", items=["ABRÍ «LIGHTING»", "BUSCÁ «CLOCKTIME»", "CAMBIÁ LA HORA"],
         icons=["check", "check", "star"], step=0.9, dur=5.0, source="Roblox Creator Hub (Lighting)"),
    dict(type="versus", title="CLOCKTIME", left=("EN 12", "DÍA"), right=("EN 0", "NOCHE"), dur=4.4,
         source="Roblox Creator Hub"),
    dict(type="hook", kicker="O TAMBIÉN", lines=[("EN «TIMEOFDAY»", "w"), ("ESCRIBÍ", "w"), ("21:30", "y")],
         sizes=(110, 120, 200), dur=3.8, source="Roblox Creator Hub (Lighting)"),
    dict(type="alert", lines=[("NO CAMBIA", "w"), ("SOLA", "r")], sizes=(130, 160),
         sub="para que avance, hace falta un script", dur=4.0),
    dict(type="hook", kicker="AHORA VOS", lines=[("PROBALO", "y"), ("EN TU JUEGO", "w")],
         sizes=(170, 130), icon="cube", dur=3.2),
    dict(type="outro", dur=3.0),
], title="hace-de-noche-tu-juego", audio="asmr")
if __name__ == "__main__": main(ep)
