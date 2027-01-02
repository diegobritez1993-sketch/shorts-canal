"""Duo Bloxyy · 2027-01-02 14:00 · Historia · VOZ IA + MÚSICA
Fuentes: blog oficial de Roblox (archivo) "ROBLOX Introduces Robux to Trading System", Alan Fackler, 6/12/2012: los socios
de Builders Club ya podían intercambiar ítems limitados; desde ese día se pueden sumar Robux a un intercambio, con la
tarifa del 30% (de 100 Robux, 30 se descuentan).
Blog oficial de Roblox (archivo) "Trade All the Things", John Shedletsky, 26/4/2013: intercambiar es exclusivo de Builders
Club; una semana antes se aflojó la restricción y ya se pueden tener varias copias del mismo limitado.
Roblox Help Center art. 203313310 (Trading System): hoy hay que hacer el control de edad; 2 intercambios gratis por mes,
ilimitados con Roblox Plus; se intercambian ítems Limited y Limited U creados por Roblox; 30% de tarifa en Robux."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA", lines=[("¿SIEMPRE", "w"), ("SE PUDO", "w"), ("INTERCAMBIAR?", "y")],
         sizes=(150, 150, 140), icon="question", dur=3.6,
         vo="¿Siempre se pudo intercambiar ítems en Roblox?"),
    dict(type="hook", kicker="ANTES", lines=[("SOLO CON", "w"), ("BUILDERS CLUB", "y")],
         sizes=(150, 130), icon="lock", dur=3.8, source="Blog de Roblox (26/4/2013)",
         vo="No. Antes era solo para los de Bílders Clab."),
    dict(type="change", name="ROBUX EN TRADES", label="DICIEMBRE DE 2012", before="NO", after="SÍ", up=True,
         note="antes: solo ítem por ítem", dur=4.2, source="Blog de Roblox (6/12/2012)",
         vo="En diciembre de dos mil doce, se pudieron sumar Robux a los trueques."),
    dict(type="stat", value=30, suffix="%", label="DE TARIFA", sub="de 100 Robux, 30 se descuentan",
         dur=4.0, source="Blog de Roblox (6/12/2012)",
         vo="Pero con una tarifa del treinta por ciento."),
    dict(type="versus", title="HOY", left=("SIN PLUS, AL MES", "2"), right=("CON PLUS", "ILIMITADO"),
         dur=4.4, source="Roblox Help Center · Trading System",
         vo="Hoy, sin Roblox Plus tenés dos por mes. Con Plus, ilimitados."),
    dict(type="question", q=["¿VOS", "INTERCAMBIÁS?"], options=["SÍ, SIEMPRE", "NUNCA"], dur=3.6,
         vo="¿Y vos, intercambiás o nunca?"),
    dict(type="outro", dur=3.0),
], title="intercambiar-era-exclusivo", audio="musica")
if __name__ == "__main__": main(ep)
