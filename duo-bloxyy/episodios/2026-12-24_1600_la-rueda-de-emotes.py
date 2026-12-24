"""Duo Bloxyy · 2026-12-24 16:00 · Secretos · VOZ IA + ASMR
Fuentes: DevForum de Roblox, "Move the emote button off the > key" (respuesta de Automationeer, 28/4/2020): la tecla
por defecto del menú de emotes es el punto "." ("The . key was selected as it was originally reserved for the camera").
Roblox Creator Hub "Emotes" (create.roblox.com/docs/characters/emotes): se equipan hasta 8 emotes en la rueda, empiezan
arriba y siguen en el sentido de las agujas del reloj; el menú también está arriba a la derecha del juego.
Technobezz "How to use emotes in Roblox": en PC apretás "." (sin Shift) y después un número del 1 al 8; los emotes se
ponen en la rueda desde el Editor de avatar (8 lugares); en el celu, menú → Emotes. Algunos juegos lo desactivan."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO", lines=[("¿TODAVÍA", "w"), ("ESCRIBÍS /E?", "y"), ("HAY ATAJO", "g")],
         sizes=(140, 160, 170), icon="star", dur=3.8,
         vo="¿Todavía escribís barra e para bailar? Hay un atajo."),
    dict(type="hook", kicker="EN LA COMPU", lines=[("APRETÁ", "w"), ("EL PUNTO", "y"), ("( . )", "y")],
         sizes=(150, 190, 220), icon="cube", dur=4.2, source="DevForum de Roblox, 28/4/2020",
         vo="En la compu, apretá la tecla punto. Se abre la rueda de emotes."),
    dict(type="list", title="CÓMO SE USA", items=["TECLA  .", "NÚMERO DEL 1 AL 8", "¡Y BAILÁS!"],
         icons=["star", "check", "trophy"], step=0.9, dur=4.6, source="Technobezz; Roblox Creator Hub",
         vo="Punto, después un número del uno al ocho, y listo."),
    dict(type="stat", title="ENTRAN HASTA", value=8, label="EMOTES EN LA RUEDA", sub="se eligen en el Editor de avatar",
         dur=4.4, source="Roblox Creator Hub · Emotes",
         vo="En la rueda entran hasta ocho. Los elegís en el editor de avatar."),
    dict(type="versus", title="¿Y EN EL CELU?", left=("COMPU", "TECLA ."), right=("CELU", "MENÚ"),
         dur=4.2, source="Technobezz",
         vo="En el celu, tocá el menú y después Emotes."),
    dict(type="question", q=["¿CUÁL ES TU", "EMOTE FAVORITO?"], options=["BAILE", "SALUDO", "OTRO"], dur=3.8,
         vo="¿Cuál es tu emote favorito? Comentá."),
    dict(type="outro", dur=3.0),
], title="la-rueda-de-emotes", audio="asmr")
if __name__ == "__main__": main(ep)
