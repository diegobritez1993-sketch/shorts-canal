"""Duo Bloxyy · 2026-12-29 18:00 · Misterios (resueltos) · VOZ IA + MISTERIO
Fuentes: Roblox DevForum "Rare Username List" (lista de los primeros usuarios): ID 1 = "ROBLOX", ID 2 = John Doe,
ID 3 = Jane Doe, ID 156 = builderman. Roblox Wiki (Fandom) "Player:David.baszucki": su cuenta (builderman)
"originally had the ID 1, then was swapped with the newest account at that time in 2007".
Roblox Wiki (Fandom) "Community:John Doe and Jane Doe": "John Doe's user ID is #2, while Jane Doe's user ID is #3"."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO", lines=[("¿QUIÉN ES", "w"), ("EL JUGADOR", "w"), ("NÚMERO 1?", "y")],
         sizes=(140, 140, 190), icon="question", dur=3.6,
         vo="¿Quién es el jugador número uno de Roblox?"),
    dict(type="trivia", q=["¿QUIÉN TIENE", "EL ID 1?"], options=["A) BUILDERMAN", "B) JOHN DOE", "C) LA CUENTA ROBLOX"],
         answer=2, dur=7.0, source="Roblox DevForum · Rare Username List",
         vo="¿Bílderman, Yon Dou, o la cuenta Roblox?"),
    dict(type="hook", kicker="LA VERDAD", lines=[("LA CUENTA", "w"), ("«ROBLOX»", "y")],
         sizes=(150, 200), icon="trophy", dur=3.6, source="Roblox DevForum · Rare Username List",
         vo="La verdad: el número uno es la cuenta llamada Roblox."),
    dict(type="alert", lines=[("¿Y", "w"), ("BUILDERMAN?", "y")], sizes=(130, 140),
         sub="TENÍA EL 1 Y SE LO CAMBIARON EN 2007", dur=4.2, source="Roblox Wiki (Fandom) · David.baszucki",
         vo="Bílderman tenía el uno, pero en dos mil siete se lo cambiaron."),
    dict(type="list", title="LOS PRIMEROS", items=["ID 1 · ROBLOX", "ID 2 · JOHN DOE", "ID 3 · JANE DOE", "ID 156 · BUILDERMAN"],
         icons=["trophy", "ghost", "ghost", "star"], step=0.75, dur=4.8, source="Roblox DevForum · Rare Username List",
         vo="Dos, Yon Dou. Tres, Yein Dou. Bílderman, ciento cincuenta y seis."),
    dict(type="question", q=["¿SABÉS TU", "NÚMERO DE ID?"], options=["SÍ", "NO"], dur=3.6,
         vo="¿Vos sabés tu número? Comentá."),
    dict(type="outro", dur=3.0),
], title="el-jugador-numero-1", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
