"""Duo Bloxyy · 2026-12-20 20:00 · Secretos (Studio) · VOZ IA + MÚSICA
Fuente: Roblox Creator Hub "Model tab" (create.roblox.com/docs/studio/model-tab): Lock Tool = Alt+L (Mac ⌥L);
Group as Folder = Alt+Ctrl+G (⌥⌘G); Transform coordinates toggle (mundo/local) = Ctrl+L (⌘L).
Roblox DevForum "Allow selecting locked parts by holding a key combination": "Locking parts currently serves as a way
to prevent unintentional modifications to parts"; las piezas bloqueadas no se pueden seleccionar sin desbloquearlas."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("3 ATAJOS", "y"), ("QUE CASI", "w"), ("NADIE USA", "w")],
         sizes=(200, 150, 150), icon="lock", dur=3.6,
         vo="Tres atajos de Roblox Studio que casi nadie usa."),
    dict(type="hook", kicker="ATAJO 1 · ALT + L", lines=[("BLOQUEA", "y"), ("PIEZAS", "w")], sizes=(190, 170),
         icon="lock", dur=4.6, source="Roblox Creator Hub (Model tab)",
         vo="Uno: Alt más L bloquea piezas, así no las movés sin querer."),
    dict(type="change", name="ATAJO 2 · CTRL + L", label="FLECHAS PARA MOVER", before="MUNDO", after="LOCAL", up=True,
         note="cambia hacia dónde apuntan", dur=4.4, source="Roblox Creator Hub (Model tab)",
         vo="Dos: Control más L cambia las flechas entre mundo y local."),
    dict(type="hook", kicker="ATAJO 3 · CTRL + ALT + G", lines=[("AGRUPA EN", "w"), ("CARPETA", "y")], sizes=(150, 190),
         icon="gift", dur=4.4, source="Roblox Creator Hub (Model tab)",
         vo="Tres: Control, Alt y G agrupa todo en una carpeta."),
    dict(type="alert", lines=[("¿NO PODÉS", "w"), ("SELECCIONAR?", "y")], sizes=(130, 130),
         sub="desbloqueala con Lock", dur=4.4, source="Roblox DevForum",
         vo="¿No podés seleccionar una pieza? Seguro está bloqueada."),
    dict(type="question", q=["¿CUÁL VAS", "A PROBAR?"], options=["ALT+L", "CTRL+L"], dur=3.6,
         vo="¿Cuál vas a probar primero? Comentá."),
    dict(type="outro", dur=3.0),
], title="tres-atajos-de-studio", audio="musica")
if __name__ == "__main__": main(ep)
