"""Duo Bloxyy · 2026-12-02 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: BusinessWire (comunicado de Roblox, 23/3/2020): 7ª edición de los Bloxy Awards, sábado 21 de marzo de 2020,
transmitida en vivo dentro de Roblox en una experiencia especial; "more than 600,000 players and creators" la vieron en vivo;
pico de casi 4 millones de jugadores a la vez en la plataforma. PocketGamer.biz (24/3/2020) confirma 600.000.
Xbox Wire (2/4/2021): "8th Annual Bloxy Awards", vista en una pantalla gigante dentro de un barco en el hub.
Pro Game Guides: en 2022 los Bloxys se rebautizaron "Roblox Innovation Awards" (anuncio del 14/7/2022 en el blog de Roblox).
(El año exacto del primer Bloxy no se da: las fuentes no coinciden.)"""
from _base import *
ep = Episode([
    dict(type="hook", kicker="COSAS QUE NO SABÍAS", lines=[("ROBLOX TENÍA", "w"), ("SUS PROPIOS", "w"), ("PREMIOS", "y")],
         sizes=(130, 130, 190), icon="trophy", dur=3.6),
    dict(type="hook", kicker="SE LLAMABAN", lines=[("LOS BLOXYS", "y"), ("A LOS MEJORES", "w"), ("JUEGOS Y CREADORES", "w")],
         sizes=(170, 110, 90), icon="star", dur=3.8, source="BusinessWire (Roblox); Xbox Wire"),
    dict(type="trivia", q=["¿DÓNDE FUE", "LA GALA DE 2020?"], options=["A) EN UN TEATRO", "B) DENTRO DE ROBLOX", "C) EN LA TELE"],
         answer=1, dur=7.0, source="BusinessWire (Roblox), 2020"),
    dict(type="stat", value=600000, label="LA VIERON EN VIVO", sub="7ª edición, 21 de marzo de 2020",
         source="BusinessWire; PocketGamer.biz", dur=4.2),
    dict(type="change", name="LOS PREMIOS", label="EN 2022 CAMBIARON DE NOMBRE", before="BLOXYS", after="INNOVATION AWARDS", up=True,
         note="anunciado en julio de 2022", source="Pro Game Guides", dur=4.4),
    dict(type="question", q=["¿LOS", "CONOCÍAS?"], options=["SÍ", "NI IDEA"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="los-premios-de-roblox", audio="musica")
if __name__ == "__main__": main(ep)
