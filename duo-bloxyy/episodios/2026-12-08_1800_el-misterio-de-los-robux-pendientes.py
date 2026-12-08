"""Duo Bloxyy · 2026-12-08 18:00 · Misterios (resueltos) · SOLO TEXTO + MISTERIO
Fuente: Roblox DevForum, anuncio oficial "Incoming Adjustment to 'Pending Sales' Waiting Period" (Kairomatic, Developer
Relations, 23/10/2020): desde el 27 de octubre, las ventas de remeras, pantalones, Game Passes, developer products e ítems
UGC pasan de "a three-day waiting period" a "three to seven days, depending on risk of fraud or abuse", para "catch and
shut down suspicious activity"."""
from _base import *
ep = Episode([
    dict(type="alert", lines=[("VENDISTE ALGO", "w"), ("Y NO LLEGAN", "r"), ("LOS ROBUX", "r")], sizes=(120, 130, 130),
         sub="¿TE ROBARON?", dur=3.6),
    dict(type="hook", kicker="LA VERDAD", lines=[("ESTÁN", "w"), ("PENDIENTES", "y")], sizes=(160, 170),
         icon="clock", dur=3.4, source="Roblox DevForum (anuncio oficial)"),
    dict(type="change", name="LA ESPERA", label="DESDE OCTUBRE 2020", before="3 DÍAS", after="3 A 7 DÍAS", up=True,
         note="según el riesgo de estafa", source="Roblox DevForum, 23/10/2020", dur=4.4),
    dict(type="list", title="QUÉ VENTAS ESPERAN", items=["REMERAS Y PANTALONES", "GAME PASSES", "ÍTEMS UGC"],
         icons=["star", "gift", "cube"], step=0.7, dur=4.6, source="Roblox DevForum, 2020"),
    dict(type="hook", kicker="¿POR QUÉ?", lines=[("PARA CAZAR", "w"), ("ESTAFAS", "r")], sizes=(150, 180),
         icon="lock", dur=3.6, source="Roblox: \"detectar actividad sospechosa\""),
    dict(type="question", q=["¿YA VENDISTE", "ALGO EN ROBLOX?"], options=["SÍ", "TODAVÍA NO"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="el-misterio-de-los-robux-pendientes", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
