"""Duo Bloxyy · 2026-12-25 14:00 · Historia · VOZ IA + MÚSICA
Fuentes: Roblox DevForum "UGC Catalog is now live!" (15/8/2019): el catálogo UGC arranca con sombreros (Hat Accessories),
solo unos pocos desarrolladores elegidos pueden subir (con experiencia en 3D), se suman más en tandas en 2019 y 2020;
cualquiera puede ver y comprar los ítems; al principio no se permiten Limiteds ni reventa; las remeras, camisas y
pantalones de la comunidad ya existían.
Roblox Newsroom "Paving the Road to a User-Generated Catalog" (agosto 2019): nueva categoría "Community Creations";
hasta ese momento la comunidad vendía camisas y pantalones; los sombreros fueron el primer tipo nuevo abierto a creadores;
la meta: accesorios, animaciones, paquetes y más."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA", lines=[("ANTES, LOS", "w"), ("SOMBREROS", "y"), ("ERAN DE ROBLOX", "w")],
         sizes=(140, 180, 120), icon="star", dur=3.8,
         vo="Antes, los sombreros los hacía solo Roblox."),
    dict(type="versus", title="HASTA 2019", left=("JUGADORES", "ROPA"), right=("ROBLOX", "SOMBREROS"),
         dur=4.4, source="Roblox Newsroom, agosto 2019",
         vo="Los jugadores podían vender camisas y pantalones. Los sombreros, no."),
    dict(type="hook", kicker="15 DE AGOSTO DE 2019", lines=[("LLEGA EL", "w"), ("CATÁLOGO", "y"), ("UGC", "g")],
         sizes=(130, 170, 230), icon="gift", dur=4.2, source="Roblox DevForum, 15/8/2019",
         vo="En agosto de dos mil diecinueve llegó el catálogo hecho por la comunidad."),
    dict(type="list", title="CÓMO EMPEZÓ", items=["SOLO SOMBREROS", "POCOS CREADORES", "SIN REVENTA"],
         icons=["star", "lock", "down"], step=0.9, dur=4.6, source="Roblox DevForum, 15/8/2019",
         vo="Al principio, solo sombreros, pocos creadores elegidos y sin reventa."),
    dict(type="change", name="DESPUÉS", label="SE FUE ABRIENDO", before="UNOS POCOS", after="MÁS CREADORES",
         up=True, note="en tandas, durante 2019 y 2020", dur=4.2, source="Roblox DevForum, 15/8/2019",
         vo="Después se fueron sumando más creadores, de a tandas."),
    dict(type="question", q=["¿QUÉ ACCESORIO", "CREARÍAS VOS?"], options=["SOMBRERO", "ALAS", "MOCHILA"], dur=3.8,
         vo="¿Qué accesorio crearías vos? Comentá."),
    dict(type="outro", dur=3.0),
], title="los-sombreros-eran-solo-de-roblox", audio="musica")
if __name__ == "__main__": main(ep)
