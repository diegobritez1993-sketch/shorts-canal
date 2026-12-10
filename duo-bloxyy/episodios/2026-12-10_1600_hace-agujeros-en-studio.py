"""Duo Bloxyy · 2026-12-10 16:00 · Secretos (Studio) · VOZ IA + ASMR
Fuente: Roblox Creator Hub "Solid modeling" (create.roblox.com/docs/parts/solid-modeling): pestaña Model;
Union Shift+Ctrl+G (une partes en un solo sólido), Intersect Shift+Ctrl+I (deja solo la parte que se superpone),
Negate Shift+Ctrl+N (la parte se vuelve translúcida rojiza y al unirla recorta su forma: agujeros y huecos),
Separate Shift+Ctrl+U (deshace la unión). En Mac: Shift+Cmd."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("¿CÓMO SE", "w"), ("HACE UNA", "w"), ("PUERTA?", "y")],
         sizes=(140, 140, 190), icon="cube", dur=3.6,
         vo="¿Cómo se hace un agujero en una pared en Roblox Studio?"),
    dict(type="list", title="PESTAÑA MODEL", items=["UNION · UNIR", "NEGATE · RESTAR", "INTERSECT · CRUZAR", "SEPARATE · DESHACER"],
         icons=["cube", "down", "star", "up"], step=0.7, dur=5.0, source="Roblox Creator Hub \"Solid modeling\"",
         vo="En la pestaña Model hay cuatro botones secretos para modelar."),
    dict(type="change", name="PASO 1", label="NEGATE", before="BLOQUE", after="ROJIZO", up=False,
         note="Ctrl + Shift + N", source="Roblox Creator Hub", dur=4.4,
         vo="Poné un bloque donde va la puerta y apretá Negate. Se pone rojizo."),
    dict(type="change", name="PASO 2", label="UNION", before="PARED + BLOQUE", after="¡AGUJERO!", up=True,
         note="Ctrl + Shift + G", source="Roblox Creator Hub", dur=4.4,
         vo="Seleccioná la pared y el bloque, y apretá Union. Listo, agujero."),
    dict(type="alert", lines=[("¿TE SALIÓ MAL?", "w"), ("CTRL+SHIFT+U", "y")], sizes=(110, 120), sub="SEPARATE LO DESHACE",
         source="Roblox Creator Hub", dur=4.0,
         vo="¿Te salió mal? Separate lo separa de nuevo."),
    dict(type="question", q=["¿QUÉ VAS A", "CONSTRUIR?"], options=["UNA CASA", "UN CASTILLO", "UN OBBY"], dur=4.2,
         vo="¿Qué vas a construir? Contame abajo."),
    dict(type="outro", dur=3.0),
], title="hace-agujeros-en-studio", audio="asmr")
if __name__ == "__main__": main(ep)
