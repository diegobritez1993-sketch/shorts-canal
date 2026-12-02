"""Duo Bloxyy · 2026-12-02 20:00 · Secretos (Roblox Studio) · VOZ IA + MÚSICA
Fuente: Roblox Creator Hub "Studio testing modes" (create.roblox.com/docs/studio/testing-modes): en el menú de modos de
prueba elegir "Server & Clients", elegir cuántos clientes ("Usually 1–2 clients is sufficient, although you can simulate up
to eight"), apretar Play o F7; "End Session" cierra todo. "Device Simulator" para ver cómo se ve en un dispositivo que no tenés."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETOS DE STUDIO", lines=[("PROBÁ TU JUEGO", "w"), ("CON 8 JUGADORES", "y"), ("ESTANDO SOLO", "w")],
         sizes=(115, 115, 130), icon="cube", dur=3.8,
         vo="Podés probar tu juego con ocho jugadores, estando solo."),
    dict(type="list", title="CÓMO SE HACE", items=["MENÚ DE PRUEBA", "SERVER & CLIENTS", "ELEGÍ CUÁNTOS", "APRETÁ F7"],
         icons=["cube", "check", "question", "star"], step=0.6, dur=5.0, source="Roblox Creator Hub \"Studio testing modes\"",
         vo="En el menú de prueba elegí Server and Clients, cuántos jugadores, y apretá efe siete."),
    dict(type="stat", value=8, label="JUGADORES SIMULADOS", sub="como máximo (con 1 o 2 suele alcanzar)",
         source="Roblox Creator Hub", dur=4.0,
         vo="Hasta ocho. Aunque con uno o dos suele alcanzar."),
    dict(type="hook", kicker="Y HAY MÁS", lines=[("DEVICE SIMULATOR:", "y"), ("MIRÁ CÓMO SE VE", "w"), ("EN UN CELU", "w")],
         sizes=(105, 115, 140), icon="star", dur=4.4, source="Roblox Creator Hub",
         vo="Y con el Device Simulator ves cómo queda en un celu que no tenés."),
    dict(type="hook", kicker="EL TRUCO", lines=[("PROBALO CON 2", "y"), ("ANTES DE", "w"), ("PUBLICAR", "w")],
         sizes=(140, 120, 150), icon="check", dur=4.0,
         vo="El truco: probalo con dos antes de publicar."),
    dict(type="outro", dur=3.0),
], title="proba-tu-juego-con-8", audio="musica")
if __name__ == "__main__": main(ep)
