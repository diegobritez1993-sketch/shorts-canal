"""Duo Bloxyy · 2026-12-30 16:00 · Secretos (Studio) · VOZ IA + ASMR
Fuentes: Roblox Creator Hub "Trails" (create.roblox.com/docs/effects/trails): en el Explorer, + sobre la pieza → insertar
dos Attachments y un Trail; en el Trail poner Attachment0 y Attachment1 (dos distintos); la distancia entre los
attachments es el ancho de la estela; mover la pieza para verla; si falta un attachment, deja de dibujarse.
Creator Hub, clase Trail: Lifetime por defecto 2 segundos (entre 0,01 y 20); sin Texture se ve como un plano sólido."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("DEJÁ UNA", "w"), ("ESTELA", "y"), ("AL MOVERTE", "w")],
         sizes=(140, 210, 140), icon="star", dur=3.6,
         vo="¿Querés que algo deje una estela al moverse?"),
    dict(type="list", title="CÓMO SE HACE", items=["+ EN LA PIEZA", "2 ATTACHMENTS", "1 TRAIL"],
         icons=["cube", "check", "star"], step=0.9, dur=4.6, source="Roblox Creator Hub · Trails",
         vo="En la pieza tocá el más. Poné dos atáchments y un treil."),
    dict(type="alert", lines=[("CONECTALOS", "y"), ("EN EL TRAIL", "w")], sizes=(140, 120),
         sub="Attachment0 y Attachment1", dur=4.2, source="Roblox Creator Hub · Trails",
         vo="En el treil, elegí los dos atáchments. Si falta uno, no se ve."),
    dict(type="hook", kicker="EL TRUCO", lines=[("MÁS SEPARADOS", "w"), ("= MÁS ANCHA", "y")],
         sizes=(130, 150), icon="up", dur=3.8, source="Roblox Creator Hub · Trails",
         vo="Más separados los atáchments, más ancha la estela."),
    dict(type="versus", title="CUÁNTO DURA", left=("POR DEFECTO", "2 S"), right=("MÁXIMO", "20 S"),
         dur=4.2, source="Roblox Creator Hub · clase Trail (Lifetime)",
         vo="Dura dos segundos, y la podés estirar hasta veinte."),
    dict(type="question", q=["¿A QUÉ LE", "PONDRÍAS ESTELA?"], options=["ESPADA", "AUTO"], dur=3.6,
         vo="¿A qué le pondrías estela? Comentá."),
    dict(type="outro", dur=3.0),
], title="deja-una-estela", audio="asmr")
if __name__ == "__main__": main(ep)
