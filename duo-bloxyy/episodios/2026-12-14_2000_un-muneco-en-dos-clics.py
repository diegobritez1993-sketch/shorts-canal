"""Duo Bloxyy · 2026-12-14 20:00 · Secretos (Studio) · VOZ IA + MÚSICA
Fuente: Roblox Creator Hub "Rig Generator" (create.roblox.com/docs/studio/rig-builder): botón Character en la pestaña
Avatar (o Home) de Studio; elegís R6 (6 partes) o R15 (15 partes); forma Masculine o Feminine y un estilo;
el muñeco aparece en el mapa y en el Explorer con el nombre "Rig". La ropa en capas solo se puede poner en R15."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("UN MUÑECO", "w"), ("EN 2 CLICS", "y")],
         sizes=(150, 180), icon="cube", dur=3.6,
         vo="Hacé un muñeco en Roblox Studio en dos clics."),
    dict(type="change", name="PASO 1", label="PESTAÑA AVATAR", before="BOTÓN", after="CHARACTER", up=True,
         source="Roblox Creator Hub", dur=4.2,
         vo="Andá a la pestaña Avatar y tocá Cárakter."),
    dict(type="versus", title="PASO 2: ELEGÍ", left=("6 PARTES", "R6"), right=("15 PARTES", "R15"),
         dur=4.4, source="Roblox Creator Hub",
         vo="Elegí el cuerpo: erre seis, o erre quince."),
    dict(type="hook", kicker="PASO 3", lines=[("¡APARECE!", "g"), ("SE LLAMA \"RIG\"", "w")],
         sizes=(170, 120), icon="check", dur=4.0, source="Roblox Creator Hub",
         vo="Elegí un estilo y aparece en el mapa. Se llama Rig."),
    dict(type="alert", lines=[("¿ROPA EN CAPAS?", "w"), ("SOLO EN R15", "y")], sizes=(110, 140),
         sub="USALO DE NPC", source="Roblox Creator Hub", dur=4.0,
         vo="Ojo: la ropa en capas va solo en erre quince."),
    dict(type="question", q=["¿QUÉ NPC", "HARÍAS?"], options=["UN GUARDIA", "UN VENDEDOR", "UN JEFE FINAL"], dur=4.4,
         vo="¿Y vos, qué NPC harías? Comentá."),
    dict(type="outro", dur=3.0),
], title="un-muneco-en-dos-clics", audio="musica")
if __name__ == "__main__": main(ep)
