"""Duo Bloxyy · 2026-12-11 18:00 · Misterios (resueltos) · VOZ IA + MISTERIO
Fuente: Roblox DevForum, anuncio oficial "Removal of Experimental Mode" (25/7/2018): "Experimental Mode has been
entirely discontinued"; todos los juegos pasaron a Non-Experimental Mode; se deja atrás el modelo en que el cliente
podía hacer cambios directamente en el servidor ("not the industry standard"), "to improve the safety and security of
games on the Roblox platform". (Modo experimental = juegos sin FilteringEnabled.)
Consejo final: no descargar programas de "hacks" (riesgo para la cuenta), en línea con las recomendaciones de seguridad."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO DE ROBLOX", lines=[("¿HACKERS QUE", "w"), ("BORRABAN", "r"), ("EL MAPA?", "y")],
         sizes=(130, 170, 160), icon="ghost", dur=3.6,
         vo="¿Es verdad que antes los hackers podían borrar el mapa entero?"),
    dict(type="hook", kicker="LO QUE SE CONTABA", lines=[("UNO HACÍA", "w"), ("UN CAMBIO...", "y"), ("Y LO VEÍAN TODOS", "r")],
         sizes=(130, 140, 110), icon="alert", dur=4.2,
         vo="Se contaba que alguien cambiaba algo, y lo veía todo el servidor."),
    dict(type="hook", kicker="LA VERDAD", lines=[("ERA REAL:", "y"), ("EL \"MODO", "w"), ("EXPERIMENTAL\"", "w")],
         sizes=(150, 130, 130), icon="question", dur=4.2, source="Roblox DevForum, 25/7/2018",
         vo="Y era verdad. En el modo experimental, tu compu podía cambiar el servidor."),
    dict(type="versus", title="¿LO VEÍAN TODOS?", left=("ANTES", "SÍ"), right=("DESDE 2018", "NO"),
         source="Roblox DevForum, 25/7/2018", dur=4.6,
         vo="Pero en julio de dos mil dieciocho Roblox lo apagó para siempre, por seguridad."),
    dict(type="alert", lines=[("NUNCA BAJES", "w"), ("\"HACKS\"", "r")], sizes=(130, 160),
         sub="TE PUEDEN ROBAR LA CUENTA", dur=4.0,
         vo="Y ojo: nunca bajes programas de hacks. Te pueden robar la cuenta."),
    dict(type="question", q=["¿VISTE UN", "HACKER?"], options=["SÍ", "NO"], dur=4.0,
         vo="¿Viste un hacker alguna vez? Contame."),
    dict(type="outro", dur=3.0),
], title="los-hackers-de-antes", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
