"""Duo Bloxyy · 2026-12-03 18:00 · Misterios y leyendas · VOZ IA + MISTERIO
Fuente: TechRadar (6/5/2020) "Hackers breach Roblox security to access user information" (según Motherboard): un hacker
sobornó a un empleado de Roblox para entrar al panel interno de atención al cliente; desde ahí podía ver datos como el email,
cambiar contraseñas, sacar la verificación en dos pasos, banear y dar moneda del juego; "only accessed a handful of
accounts"; Roblox avisó a "the small number of users who were affected" y reportó al hacker en HackerOne."""
from _base import *
ep = Episode([
    dict(type="alert", lines=[("¿HACKEARON", "w"), ("ROBLOX?", "r")], sizes=(140, 160), sub="¿PASÓ DE VERDAD?", dur=3.6,
         vo="¿Alguna vez hackearon Roblox de verdad?"),
    dict(type="hook", kicker="EL RUMOR", lines=[("TODAS", "w"), ("LAS CUENTAS", "w"), ("EN PELIGRO", "r")],
         sizes=(150, 140, 150), icon="ghost", dur=4.0,
         vo="El rumor decía que todas las cuentas estaban en peligro."),
    dict(type="hook", kicker="2020 · LO QUE PASÓ", lines=[("UN HACKER", "w"), ("SOBORNÓ A", "w"), ("UN EMPLEADO", "y")],
         sizes=(140, 140, 140), icon="alert", dur=4.4, source="TechRadar (Motherboard), 2020",
         vo="En dos mil veinte, un hacker sobornó a un empleado de Roblox."),
    dict(type="list", title="ENTRÓ AL PANEL DE SOPORTE", items=["VEÍA EMAILS", "CAMBIABA CONTRASEÑAS", "SACABA LOS 2 PASOS"],
         icons=["question", "lock", "alert"], step=0.7, dur=5.0, source="TechRadar, 2020",
         vo="Entró al panel de soporte: podía ver mails, cambiar contraseñas y sacar la verificación."),
    dict(type="hook", kicker="LA VERDAD", lines=[("SOLO UN", "w"), ("PUÑADO", "g"), ("DE CUENTAS", "w")],
         sizes=(140, 180, 140), icon="check", dur=4.6, source="TechRadar, 2020",
         vo="La verdad: tocó solo un puñado de cuentas, y Roblox avisó a cada afectado."),
    dict(type="hook", kicker="EL TRUCO", lines=[("ACTIVÁ LA", "w"), ("VERIFICACIÓN", "y"), ("EN 2 PASOS", "w")],
         sizes=(120, 112, 130), icon="lock", dur=4.0,
         vo="Tu mejor defensa: activá la verificación en dos pasos."),
    dict(type="outro", dur=3.0),
], title="el-hackeo-real-de-roblox", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
