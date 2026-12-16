"""Duo Bloxyy · 2026-12-16 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuente: Roblox Creator Hub "Marketplace fees and commissions" (create.roblox.com/docs/marketplace/marketplace-fees-and-commissions):
compra en el Marketplace: el creador recibe 30% y Roblox el 70% restante (sujeto a reparto progresivo); compra dentro de un
juego: creador 30%, dueño del juego 40%, Roblox 30%; reparto progresivo (solo Marketplace): 30% al precio mínimo,
37% a 1,3x, 50% a 2x y 70% a 6x o más."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("COMPRÁS UN", "w"), ("ÍTEM DE", "w"), ("100 ROBUX...", "y")],
         sizes=(140, 140, 180), icon="gift", dur=3.6),
    dict(type="trivia", q=["¿CUÁNTO SE LLEVA", "EL CREADOR?"], options=["A) 70", "B) 50", "C) 30"],
         answer=2, dur=7.0, source="Roblox Creator Hub"),
    dict(type="versus", title="EN EL MARKETPLACE", left=("CREADOR", "30%"), right=("ROBLOX", "70%"),
         dur=4.2, source="Roblox Creator Hub (comisiones)"),
    dict(type="list", title="DENTRO DE UN JUEGO", items=["CREADOR: 30%", "DUEÑO DEL JUEGO: 40%", "ROBLOX: 30%"],
         icons=["star", "trophy", "cube"], step=0.8, dur=5.0, source="Roblox Creator Hub (comisiones)"),
    dict(type="change", name="SI ES MÁS CARO", label="6 VECES EL PRECIO MÍNIMO", before="30%", after="70%", up=True,
         note="el creador gana más", source="Roblox Creator Hub (reparto progresivo)", dur=4.4),
    dict(type="outro", dur=3.0),
], title="el-creador-se-lleva-poco", audio="musica")
if __name__ == "__main__": main(ep)
