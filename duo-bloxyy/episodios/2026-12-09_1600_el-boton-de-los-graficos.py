"""Duo Bloxyy · 2026-12-09 16:00 · Secretos · SOLO TEXTO + ASMR
Fuentes: Roblox Help Center "Graphics Quality" (art. 203314310): la calidad se puede dejar en automático (la controla el
dispositivo) o manual; en Manual se mueve la barra Graphics Quality a la derecha para mejores gráficos o a la izquierda
para mejor rendimiento. Roblox DevForum (bug report "Keybinds to change graphics quality... (F10)", 2023): "I often change
graphics quality with keybinds F10 / Shift + F10" (aparece un aviso abajo a la derecha con el nivel)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE ROBLOX", lines=[("¿TE VA", "w"), ("LENTO?", "r"), ("APRETÁ F10", "y")],
         sizes=(150, 190, 150), icon="lock", dur=3.6),
    dict(type="hook", kicker="EN LA COMPU", lines=[("F10", "g"), ("SUBE LOS GRÁFICOS", "w"), ("SHIFT + F10", "r"), ("LOS BAJA", "w")],
         sizes=(170, 100, 150, 100), icon="star", dur=4.4, source="Roblox DevForum (atajos F10 / Shift+F10)"),
    dict(type="list", title="ANTES ACTIVÁ ESTO", items=["ESC: MENÚ", "CONFIGURACIÓN", "GRÁFICOS: MANUAL"],
         icons=["cube", "star", "check"], step=0.8, dur=4.8, source="Roblox Help Center, Graphics Quality"),
    dict(type="change", name="LA BARRA", label="IZQUIERDA O DERECHA", before="MÁS FLUIDO", after="MÁS LINDO", up=True,
         note="a la izquierda va más rápido", source="Roblox Help Center", dur=4.4),
    dict(type="alert", lines=[("EN AUTOMÁTICO", "w"), ("DECIDE TU EQUIPO", "y")], sizes=(110, 100),
         sub="EN MANUAL DECIDÍS VOS", dur=4.0, source="Roblox Help Center"),
    dict(type="question", q=["¿JUGÁS CON", "GRÁFICOS AL MÁXIMO?"], options=["SÍ, AL 10", "AL MÍNIMO"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="el-boton-de-los-graficos", audio="asmr")
if __name__ == "__main__": main(ep)
