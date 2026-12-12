"""Duo Bloxyy · 2026-12-12 18:00 · Misterios (resueltos) · SOLO TEXTO + MISTERIO
Fuentes: PocketGamer.biz "Roblox removes Chinese app LuoBuLeSi" (ene. 2022, cita a Reuters): LuoBuLeSi salió en China
en julio de 2021 con una filial de Tencent, separada del Roblox global; desapareció de las tiendas de apps de China el
8/12/2021; los usuarios veían un mensaje que les agradecía por usar la "versión de prueba"; ~1,7 M de descargas
(Sensor Tower); Roblox dijo que sacarla era necesario para hacer "la próxima versión de LuoBuLeSi".
Engadget (ene. 2022): duró unos cinco meses. Game World Observer (10/1/2022): con ayuda de Tencent, 1,7 M de descargas."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO DE ROBLOX", lines=[("EL ROBLOX", "w"), ("QUE", "w"), ("DESAPARECIÓ", "r")],
         sizes=(160, 130, 150), icon="ghost", dur=3.6),
    dict(type="hook", kicker="JULIO DE 2021", lines=[("LLEGÓ A CHINA:", "w"), ("\"LUOBULESI\"", "y")],
         sizes=(120, 140), icon="cube", dur=4.0, source="PocketGamer.biz (Reuters)"),
    dict(type="trivia", q=["¿CUÁNTO", "DURÓ?"], options=["A) 5 AÑOS", "B) 5 MESES", "C) 5 DÍAS"],
         answer=1, dur=7.0, source="Engadget; PocketGamer.biz"),
    dict(type="alert", lines=[("8 DE DICIEMBRE", "w"), ("¡BORRADO!", "r")], sizes=(110, 160),
         sub="SE FUE DE LAS TIENDAS DE APPS", source="PocketGamer.biz (Reuters)", dur=3.8),
    dict(type="stat", title="YA TENÍA UNAS", value=1700000, label="DESCARGAS", sub="muchos no sabían que era una prueba",
         source="Sensor Tower, vía PocketGamer.biz", dur=4.0),
    dict(type="hook", kicker="LA VERDAD", lines=[("ERA UNA", "w"), ("\"VERSIÓN", "y"), ("DE PRUEBA\"", "y")],
         sizes=(130, 150, 150), icon="question", dur=4.4, source="Roblox a Reuters, 2022"),
    dict(type="outro", dur=3.0),
], title="el-roblox-que-desaparecio", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
