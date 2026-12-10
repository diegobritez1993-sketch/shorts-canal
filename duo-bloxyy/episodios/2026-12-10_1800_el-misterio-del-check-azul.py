"""Duo Bloxyy · 2026-12-10 18:00 · Misterios (resueltos) · SOLO TEXTO + MISTERIO
Fuentes: Roblox DevForum "Introducing the Verified Badge" (anuncio oficial, 12/9/2022): insignia para creadores,
marcas e influencers notables, "predominantly a visual indicator meant to help address impersonation"; se pide además
verificación de identidad. Roblox Help Center "Verified Badge FAQ": check azul junto al nombre; no hay solicitud, Roblox
avisa automáticamente y lo entrega cada mes; dueños de juegos con más de 1 M de horas jugadas en 90 días; creadores de
ítems con 2 M de Robux de ingresos y 200.000 ítems vendidos en 90 días; ID verificada, autenticador activado y actividad
en los últimos 180 días; si intentás vender o falsificar la insignia quedás sin derecho a tenerla."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO RESUELTO", lines=[("¿QUÉ ES EL", "w"), ("CHECK AZUL?", "y")],
         sizes=(150, 160), icon="check", dur=3.4),
    dict(type="trivia", q=["¿CÓMO SE", "CONSIGUE?"], options=["A) CON ROBUX", "B) TE LO DA ROBLOX", "C) PIDIÉNDOLO"],
         answer=1, dur=7.0, source="Roblox Help Center"),
    dict(type="hook", kicker="SEPTIEMBRE 2022", lines=[("NACIÓ CONTRA", "w"), ("LOS IMPOSTORES", "r")], sizes=(130, 130),
         icon="ghost", dur=3.8, source="Roblox DevForum, 12/9/2022"),
    dict(type="list", title="QUIÉN LO RECIBE", items=["JUEGOS: +1M HORAS JUGADAS", "ROPA: +200.000 VENTAS", "IDENTIDAD VERIFICADA"],
         icons=["trophy", "star", "lock"], step=0.7, dur=4.6, source="Roblox Help Center (últimos 90 días)"),
    dict(type="alert", lines=[("NO SE COMPRA", "w"), ("NI SE VENDE", "r")], sizes=(130, 140), sub="SI TE LO OFRECEN, ES TRAMPA",
         source="Roblox Help Center", dur=4.0),
    dict(type="question", q=["¿CONOCÉS A ALGUIEN", "CON CHECK AZUL?"], options=["SÍ", "NO"], dur=4.2),
    dict(type="outro", dur=3.0),
], title="el-misterio-del-check-azul", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
