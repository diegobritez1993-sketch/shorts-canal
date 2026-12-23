"""Duo Bloxyy · 2026-12-23 18:00 · Misterios (resueltos) · VOZ IA + MISTERIO
Fuentes: The Spike (thespike.gg, "Korblox Deathspeaker", act. 2026): paquete oficial de la serie Korblox, armadura oscura
con detalles azules y "distinctive skeletal right leg"; cuesta 17.000 Robux; la pierna derecha no se vende sola; no hay
código verificado que lo dé gratis. TouchTapPlay (16/5/2022): 17.000 Robux, agregado en 2013, "no way to get the Korblox
Deathspeaker for free"; los métodos falsos solo cambian la skin para vos, el resto ve tu skin vieja."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO RESUELTO", lines=[("¿POR QUÉ TIENE", "w"), ("UNA SOLA", "w"), ("PIERNA?", "r")],
         sizes=(120, 170, 210), icon="ghost", dur=3.6,
         vo="¿Por qué hay jugadores con una sola pierna?"),
    dict(type="trivia", q=["¿QUÉ ES", "EN REALIDAD?"], options=["A) UN HACKER", "B) UN ÍTEM PAGO", "C) UN BUG"],
         answer=1, dur=7.0,
         vo="¿Hacker, ítem o bug? Pensalo. Tres, dos, uno."),
    dict(type="hook", kicker="LA VERDAD", lines=[("KORBLOX", "y"), ("DEATHSPEAKER", "y")], sizes=(200, 130), icon="star",
         dur=4.4, source="The Spike (2026)",
         vo="Es el paquete Córblox Dezspíker. Su pierna derecha es un hueso finito."),
    dict(type="stat", title="CUESTA", value=17000, label="ROBUX", sub="paquete completo · salió en 2013", dur=4.2,
         source="The Spike (2026); TouchTapPlay (2022)",
         vo="Cuesta diecisiete mil Robux, y salió en dos mil trece."),
    dict(type="alert", lines=[("¿KORBLOX", "w"), ("GRATIS?", "r")], sizes=(150, 170),
         sub="es estafa: los demás te ven igual", dur=4.2, source="TouchTapPlay, 16/5/2022",
         vo="¿Korblox gratis? Es estafa. Los demás te ven igual."),
    dict(type="question", q=["¿TE GUSTA", "ESE LOOK?"], options=["SÍ", "NO"], dur=3.6,
         vo="¿A vos te gusta ese look? Comentá."),
    dict(type="outro", dur=3.0),
], title="por-que-tiene-una-sola-pierna", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
