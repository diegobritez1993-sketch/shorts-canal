"""Duo Bloxyy · 2026-12-05 18:00 · Misterios (resueltos) · VOZ IA + MISTERIO
Fuentes: Roblox Help Center, artículo 203313520: los # significan que la palabra o frase fue bloqueada por los filtros,
que evitan contenido inapropiado e información personal; algunos mensajes se reescriben de forma "segura y civil".
Roblox Newsroom 5/3/2026 "Rethinking chat for fun, gameplay and civility": desde ese día las malas palabras filtradas
se reescriben con IA (en vez de solo #) en el chat de los juegos entre usuarios con control de edad; se avisa a todos
que el texto fue reescrito; las mejoras redujeron 20 veces los casos no detectados de pedir/compartir datos personales."""
from _base import *
ep = Episode([
    dict(type="alert", lines=[("¿POR QUÉ SALE", "w"), ("####", "r")], sizes=(130, 170), sub="EN EL CHAT DE ROBLOX", dur=3.4,
         vo="¿Por qué en el chat de Roblox salen esos símbolos raros?"),
    dict(type="hook", kicker="EL MISTERIO", lines=[("¿UN HACKER?", "w"), ("¿UN ERROR?", "r")],
         sizes=(140, 140), icon="question", dur=3.0, vo="¿Un hacker? ¿Un error?"),
    dict(type="list", title="ES EL FILTRO", items=["MALAS PALABRAS", "DATOS PERSONALES"],
         icons=["alert", "lock"], step=0.7, dur=4.2, source="Roblox Help Center",
         vo="No. Es el filtro: tapa malas palabras y datos personales."),
    dict(type="versus", title="DESDE MARZO 2026", left=("ANTES", "##"), right=("AHORA", "IA"), dur=4.2,
         source="Roblox Newsroom, 5/3/2026",
         vo="Desde marzo, una IA reescribe algunas malas palabras en vez de taparlas."),
    dict(type="stat", title="Y AHORA SE LE ESCAPAN", value=20, label="VECES MENOS", sub="pedidos de datos personales",
         source="Roblox Newsroom, 5/3/2026", dur=4.0,
         vo="Y se le escapan veinte veces menos pedidos de datos personales."),
    dict(type="hook", kicker="OJO", lines=[("NUNCA DES", "w"), ("TUS DATOS", "r")],
         sizes=(150, 160), icon="lock", dur=3.4, vo="Igual, nunca des tus datos en el chat."),
    dict(type="question", q=["¿TE TAPÓ", "UN MENSAJE?"], options=["SÍ, MIL VECES", "NUNCA"], dur=4.0,
         vo="¿A vos te tapó algún mensaje? Comentá."),
    dict(type="outro", dur=2.8),
], title="el-misterio-de-los-numerales", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
