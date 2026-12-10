"""Duo Bloxyy · 2026-12-10 20:00 · Historia · VOZ IA + MÚSICA
Fuente: Roblox Wiki (Fandom) "Linked Sword": creada por Shedletsky en abril de 2007 (post del foro 11/4/2007 y del
blog 12/4/2007); el corte y la estocada se agregaron en abril 2007 para Trampoline Sword Fight y Sword Fight on the
Heights; daño: tocar 5, corte (un clic) 10, estocada (doble clic) 30; arma inicial de Sword Fights on the Heights IV;
una de las herramientas de BrickBattle en Crossroads; subida al catálogo como Limited U el 2/8/2013."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("LA ESPADA", "w"), ("MÁS FAMOSA", "y"), ("DE ROBLOX", "w")],
         sizes=(160, 170, 140), icon="trophy", dur=3.6,
         vo="Esta es la espada más famosa de toda la historia de Roblox."),
    dict(type="hook", kicker="ABRIL DE 2007", lines=[("LA CREÓ", "w"), ("SHEDLETSKY", "y")], sizes=(150, 160),
         icon="cube", dur=4.0, source="Roblox Wiki \"Linked Sword\"",
         vo="Se llama Linked Sword, y la creó Shédletski en abril de dos mil siete."),
    dict(type="versus", title="DAÑO DE LA ESPADA", left=("CORTE", "10"), right=("ESTOCADA", "30"),
         source="Roblox Wiki \"Linked Sword\"", dur=4.6,
         vo="Un clic es un corte de diez. Doble clic, una estocada de treinta."),
    dict(type="list", title="DÓNDE SE USÓ", items=["SWORD FIGHTS ON THE HEIGHTS", "CROSSROADS", "CASI TODOS LOS DE ESPADAS"],
         icons=["star", "check", "trophy"], step=0.7, dur=4.6, source="Roblox Wiki",
         vo="Fue el arma de los clásicos de espadas, como Sord Faits on de Jaits."),
    dict(type="hook", kicker="AGOSTO DE 2013", lines=[("LLEGÓ AL", "w"), ("CATÁLOGO", "y"), ("COMO LIMITED", "r")],
         sizes=(140, 170, 140), icon="gift", dur=4.0, source="Roblox Wiki \"Linked Sword\"",
         vo="Y en dos mil trece llegó al catálogo como ítem limitado."),
    dict(type="question", q=["¿CORTE O", "ESTOCADA?"], options=["CORTE", "ESTOCADA"], dur=4.0,
         vo="¿Vos sos de corte o de estocada? Comentá."),
    dict(type="outro", dur=3.0),
], title="la-espada-mas-famosa", audio="musica")
if __name__ == "__main__": main(ep)
