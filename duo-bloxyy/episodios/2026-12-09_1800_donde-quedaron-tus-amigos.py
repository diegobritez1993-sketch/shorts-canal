"""Duo Bloxyy · 2026-12-09 18:00 · Misterios (resueltos) · VOZ IA + MISTERIO
Fuentes: Roblox Newsroom 17/7/2025 "Advancing safety on Roblox with age-based communication" (Matt Kaufman): Roblox
renombra Friends como Connections porque "friend" se volvió un paraguas amplio; Trusted Connections para 13+ con
estimación de edad, agregados por QR o importando contactos (relación en la vida real).
Roblox Newsroom 2/4/2026 "Expanding Trusted Friends" (Rajiv Bhatia): "We're changing Connections back to Friends";
Trusted Connections pasan a Trusted Friends, con la etiqueta "Trusted"; se agregan con QR en vivo o contactos."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO RESUELTO", lines=[("¿DÓNDE", "w"), ("QUEDARON TUS", "w"), ("AMIGOS?", "r")],
         sizes=(150, 130, 190), icon="ghost", dur=3.6,
         vo="Un día, tus amigos de Roblox desaparecieron."),
    dict(type="trivia", q=["¿QUÉ NOMBRE LES", "PUSO ROBLOX?"], options=["A) CONTACTOS", "B) CONEXIONES", "C) ALIADOS"],
         answer=1, dur=7.0, source="Roblox Newsroom, 17/7/2025",
         vo="Roblox les cambió el nombre. ¿Sabés cuál les puso? Tres, dos, uno."),
    dict(type="change", name="JULIO 2025", label="EL CAMBIO", before="AMIGOS", after="CONEXIONES", up=False,
         note="\"amigo\" les parecía muy amplio", source="Roblox Newsroom, 17/7/2025", dur=4.4,
         vo="En julio de dos mil veinticinco pasaron a llamarse conexiones."),
    dict(type="hook", kicker="ABRIL 2026", lines=[("VOLVIERON", "w"), ("LOS AMIGOS", "g")], sizes=(150, 160),
         icon="check", dur=3.8, source="Roblox Newsroom, 2/4/2026",
         vo="Pero en abril de dos mil veintiséis volvieron a ser amigos."),
    dict(type="list", title="AMIGOS DE CONFIANZA", items=["ETIQUETA \"TRUSTED\"", "SE AGREGAN CON QR", "O CON CONTACTOS"],
         icons=["star", "lock", "chat"], step=0.7, dur=4.4, source="Roblox Newsroom, 2/4/2026",
         vo="Y los amigos de confianza se agregan con un código QR, en persona."),
    dict(type="question", q=["¿AMIGOS O", "CONEXIONES?"], options=["AMIGOS", "CONEXIONES"], dur=4.0,
         vo="¿Vos cómo les decís? Comentá."),
    dict(type="outro", dur=3.0),
], title="donde-quedaron-tus-amigos", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
