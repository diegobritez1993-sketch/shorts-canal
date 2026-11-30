"""Duo Bloxyy · 2026-11-30 16:00 · Historia de Roblox · VOZ IA + ASMR
Fuente: VideoGamesChronicle "Roblox The Classic guide" (24/5/2024): evento "The Classic", 23 al 28 de mayo (2024),
una semana, después de "The Hunt"; los juegos "vuelven el reloj atrás" y se juegan como eran antes, con los viejos Tix;
los Tix aparecen tirados por los mundos de los juegos participantes; con misiones se ganan "Tokens" que se cambian por
ítems de avatar exclusivos; 15 juegos en la lista (Adopt Me, Arsenal, Bedwars, Bee Swarm Simulator, Blade Ball, Dress To
Impress, Tower Defense Simulator...); "Tokens and Tix won't expire at the end of the event".
Dot Esports: fecha de lanzamiento 23 de mayo."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("LA SEMANA QUE", "w"), ("ROBLOX VOLVIÓ", "w"), ("AL PASADO", "y")],
         sizes=(120, 130, 170), icon="clock", dur=3.8,
         vo="Hubo una semana en que Roblox volvió al pasado."),
    dict(type="hook", kicker="MAYO DE 2024", lines=[("EVENTO", "w"), ("THE CLASSIC", "y"), ("DEL 23 AL 28", "w")],
         sizes=(130, 170, 120), icon="star", dur=4.2, source="VideoGamesChronicle; Dot Esports",
         vo="Fue en mayo de dos mil veinticuatro: el evento De Clásic."),
    dict(type="stat", title="JUEGOS POPULARES", value=15, label="COMO ERAN ANTES", sub="Adopt Me, Arsenal, Blade Ball y más",
         dur=4.2, source="VideoGamesChronicle",
         vo="Quince juegos populares se podían jugar como eran antes."),
    dict(type="list", title="LO QUE VOLVIÓ", items=["LOS VIEJOS TIX", "TIX EN EL MAPA", "TOKENS POR MISIONES", "ÍTEMS EXCLUSIVOS"],
         icons=["star", "cube", "trophy", "gift"], step=0.6, dur=5.0, source="VideoGamesChronicle",
         vo="Volvieron los Tix, tirados por el mapa, y tokens para ítems exclusivos."),
    dict(type="hook", kicker="EL DETALLE", lines=[("LOS TIX", "y"), ("NO VENCÍAN", "w"), ("AL TERMINAR", "w")],
         sizes=(170, 140, 120), icon="check", dur=4.0, source="VideoGamesChronicle",
         vo="Y lo mejor: los Tix no vencían al terminar el evento."),
    dict(type="outro", dur=3.0),
], title="roblox-volvio-al-pasado", audio="asmr")
if __name__ == "__main__": main(ep)
