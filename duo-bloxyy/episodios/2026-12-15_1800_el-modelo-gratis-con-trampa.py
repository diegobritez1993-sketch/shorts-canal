"""Duo Bloxyy · 2026-12-15 18:00 · Misterios (resueltos) · VOZ IA + MISTERIO
Fuentes: Roblox DevForum "Keep Yourself Safe - 7 Tips For Toolbox Use": algunos modelos de la Caja de herramientas (Toolbox)
traen scripts que "insert viruses into your game and ruin it"; consejos: revisar los scripts de lo que bajás, preferir
creadores verificados, mirar likes/dislikes y comentarios, no bajar cosas subidas hace menos de 48 h (puede que no estén
moderadas), desconfiar de nombres "seguros". Roblox DevForum "How to remove free model / plugin viruses from your game"."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO DE ROBLOX", lines=[("TU JUEGO", "w"), ("SE LLENÓ DE", "w"), ("COSAS RARAS", "r")],
         sizes=(150, 120, 150), icon="ghost", dur=3.8,
         vo="Tu juego se llenó de cosas raras... y no fuiste vos."),
    dict(type="alert", lines=[("¿UN HACKER?", "w"), ("¿UN FANTASMA?", "r")], sizes=(130, 130),
         sub="NADIE MÁS TOCÓ TU JUEGO", dur=3.6,
         vo="¿Un hacker? ¿Un fantasma? Nadie más lo tocó."),
    dict(type="hook", kicker="LA VERDAD", lines=[("UN MODELO", "w"), ("GRATIS", "y"), ("CON TRAMPA", "r")],
         sizes=(140, 180, 150), icon="lock", dur=4.4, source="Roblox DevForum",
         vo="La verdad: un modelo gratis de la caja de herramientas, con un script escondido."),
    dict(type="list", title="CÓMO CUIDARTE", items=["REVISÁ SUS SCRIPTS", "CREADORES VERIFICADOS", "NADA DE MENOS DE 48 H"],
         icons=["check", "check", "clock"], step=0.8, dur=5.0, source="Roblox DevForum (Toolbox)",
         vo="Revisá sus scripts, usá creadores verificados, y evitá lo subido hace menos de dos días."),
    dict(type="question", q=["¿USÁS MODELOS", "GRATIS?"], options=["SÍ", "NO"], dur=4.0,
         vo="¿Vos usás modelos gratis? Comentá."),
    dict(type="outro", dur=3.0),
], title="el-modelo-gratis-con-trampa", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
