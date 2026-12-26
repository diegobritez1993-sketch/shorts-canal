"""Duo Bloxyy · 2026-12-26 20:00 · Historia · VOZ IA + MÚSICA
Fuente: Naavik (24/10/2023) "Blade Ball's UGC Success": lo hicieron Y1ddy y Chunchbunch, "dos desarrolladores amateurs de
veintipico"; exploraron la idea en enero de 2023 y lo desarrollaron en serio desde junio. La idea viene de una cadena de
juegos hechos por jugadores: el modo Pyro Dodgeball de Team Fortress 2 → Speed Dodgeball → Genji Dodgeball (Overwatch)
→ Deflect (Roblox). Un inversor puso US$ 1.500 en publicidad. Gracias a TikTok pasó de 15.000 jugadores a la vez
(6 de septiembre) a más de 100.000 (9 de septiembre de 2023); pico de más de 418.000 a la vez (RoMonitor Stats).
RoWatcher (ficha 4777817887, dic. 2026): creador Wiggity, publicado en junio de 2023, 6,6 mil millones de visitas;
desviás una pelota que persigue jugadores cada vez más rápido."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA", lines=[("¿DE DÓNDE", "w"), ("SALIÓ", "w"), ("BLADE BALL?", "y")],
         sizes=(150, 150, 180), icon="question", dur=3.6,
         vo="¿De dónde salió Blade Ball? La historia es loca."),
    dict(type="list", title="LA IDEA NO ERA NUEVA", items=["UN MODO DE OTRO JUEGO", "PASÓ DE JUEGO EN JUEGO", "DEFLECT, EN ROBLOX"],
         icons=["cube", "up", "star"], step=0.9, dur=4.6, source="Naavik, 24/10/2023",
         vo="La idea venía de un modo de otro juego, que pasó de juego en juego hasta Roblox."),
    dict(type="hook", kicker="2023", lines=[("2 CREADORES", "w"), ("DE VEINTIPICO", "y"), ("US$ 1.500", "g"), ("DE PUBLICIDAD", "w")],
         sizes=(130, 130, 160, 110), icon="gift", dur=4.6, source="Naavik, 24/10/2023",
         vo="En dos mil veintitrés, dos creadores jóvenes lo armaron con mil quinientos dólares de publicidad."),
    dict(type="change", name="SEPTIEMBRE 2023", label="LLEGÓ TIKTOK", before="15.000", after="+100.000",
         up=True, note="jugando a la vez, en solo 3 días", dur=4.4, source="Naavik, 24/10/2023",
         vo="Con TikTok, pasó de quince mil a más de cien mil jugadores en tres días."),
    dict(type="stat", title="SU PICO", value=418000, prefix="+", label="JUGANDO A LA VEZ", sub="hoy: 6.600 M de visitas",
         dur=4.2, source="Naavik (RoMonitor); RoWatcher dic. 2026",
         vo="Y llegó a más de cuatrocientos dieciocho mil a la vez."),
    dict(type="question", q=["¿BLOQUEÁS", "A TIEMPO?"], options=["SIEMPRE", "NUNCA"], dur=3.8,
         vo="¿Vos bloqueás a tiempo? Comentá."),
    dict(type="outro", dur=3.0),
], title="como-nacio-blade-ball", audio="musica")
if __name__ == "__main__": main(ep)
