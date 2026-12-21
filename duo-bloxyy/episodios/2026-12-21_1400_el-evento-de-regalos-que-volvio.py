"""Duo Bloxyy · 2026-12-21 14:00 · Historia · VOZ IA + MÚSICA
Fuentes: Net Influencer 18/12/2026 (cita a OutputLag): Giftsplosion arrancó el 17/12/2026 y va hasta el 31/12; el evento
navideño se hizo por primera vez en 2007 y siguió "on and off" hasta 2015; cajas misteriosas que se abrían con acertijos
o tareas; hoy envolvés un regalo para otro jugador y recibís uno; días de apertura 21, 26 y 31 de diciembre.
Beebom dic. 2026: el original fue de 2007 a 2015; la edición 2026 es la primera en 11 años; cada regalo trae un ítem gratis.
Pro Game Guides dic. 2026: los horarios de apertura son en hora de EE. UU. (en otras regiones puede caer al día siguiente)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("VOLVIÓ", "y"), ("DESPUÉS DE", "w"), ("11 AÑOS", "y")],
         sizes=(200, 130, 210), icon="gift", dur=3.6,
         vo="Este evento de Roblox volvió después de once años."),
    dict(type="hook", kicker="SE LLAMA", lines=[("GIFTSPLOSION", "y"), ("NACIÓ EN 2007", "w")], sizes=(150, 120),
         icon="star", dur=4.4, source="Net Influencer, 18/12/2026",
         vo="Se llama Guiftsplóushon, y nació en la Navidad de dos mil siete."),
    dict(type="change", name="¿CÓMO ERA?", label="ANTES VS. AHORA", before="ACERTIJOS", after="INTERCAMBIO", up=True,
         note="para conseguir los regalos", dur=5.0, source="Net Influencer, 18/12/2026",
         vo="Antes resolvías acertijos para abrir las cajas. Ahora, los jugadores se regalan entre ellos."),
    dict(type="list", title="ASÍ FUNCIONA", items=["ENVOLVÉS UN REGALO", "LO MANDÁS", "TE LLEGA OTRO"],
         icons=["gift", "up", "star"], dur=4.6, source="Net Influencer; Beebom, dic. 2026",
         vo="Envolvés un regalo, lo mandás, y te llega el de otro jugador."),
    dict(type="alert", lines=[("SE ABREN EL", "w"), ("21, 26 Y 31", "y"), ("DE DICIEMBRE", "w")], sizes=(110, 170, 110),
         sub="hora de Estados Unidos", dur=4.6, source="Pro Game Guides, dic. 2026",
         vo="Se abren el veintiuno, el veintiséis y el treinta y uno."),
    dict(type="question", q=["¿YA MANDASTE", "TU REGALO?"], options=["SÍ", "TODAVÍA NO"], dur=3.6,
         vo="¿Ya mandaste tu regalo? Comentá."),
    dict(type="outro", dur=3.0),
], title="el-evento-de-regalos-que-volvio", audio="musica")
if __name__ == "__main__": main(ep)
