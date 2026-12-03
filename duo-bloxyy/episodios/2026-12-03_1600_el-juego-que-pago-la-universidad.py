"""Duo Bloxyy · 2026-12-03 16:00 · Historia de Roblox · SOLO TEXTO + ASMR
Fuentes: CNBC (23/9/2019) "College student video game creator made millions from Jailbreak": Alex Balfanz ("badcc") lo hizo
siendo alumno del último año de secundaria (Trinity Preparatory, Florida) con un compañero que prefiere el anonimato;
"roughly four months" de desarrollo, mayormente después de clase; salió en 2017; en un par de meses ganó lo suficiente para
pagar 4 años de universidad en Duke (más de US$ 300.000).
Guinness World Records: "Most likes for a videogame made in Roblox" = Jailbreak, 3.373.726 likes al 2/3/2020.
(La fecha exacta de salida no se da: CNBC dice enero 2017 y otras fuentes abril 2017.)"""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("UN JUEGO", "w"), ("LE PAGÓ", "w"), ("LA UNIVERSIDAD", "y")],
         sizes=(150, 150, 130), icon="trophy", dur=3.6),
    dict(type="hook", kicker="2017 · HECHO EN LA SECUNDARIA", lines=[("JAILBREAK", "y"), ("POLICÍAS", "w"), ("Y LADRONES", "w")],
         sizes=(170, 130, 130), icon="lock", dur=4.0, source="CNBC, 2019"),
    dict(type="trivia", q=["¿CUÁNTO TARDARON", "EN HACERLO?"], options=["A) 4 MESES", "B) 2 AÑOS", "C) 5 AÑOS"],
         answer=0, dur=7.0, source="CNBC, 2019 (después de clase)"),
    dict(type="stat", value=300000, prefix="US$ ", label="4 AÑOS DE UNIVERSIDAD", sub="lo ganó en un par de meses",
         source="CNBC, 2019", dur=4.2),
    dict(type="stat", value=3373726, label="LIKES: RÉCORD GUINNESS", sub="el juego de Roblox con más likes (2020)",
         source="Guinness World Records", dur=4.2),
    dict(type="question", q=["¿POLICÍA", "O LADRÓN?"], options=["POLICÍA", "LADRÓN"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="el-juego-que-pago-la-universidad", audio="asmr")
if __name__ == "__main__": main(ep)
