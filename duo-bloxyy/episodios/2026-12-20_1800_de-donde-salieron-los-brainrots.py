"""Duo Bloxyy · 2026-12-20 18:00 · Misterios (resueltos) · SOLO TEXTO + MISTERIO
Fuente: Wikipedia "Italian brainrot" (consultada dic. 2026): memes que surgieron a principios de 2025; Tralalero
Tralala (tiburón de tres patas con zapatillas, imagen hecha con IA) es considerado el primero, atribuido a un usuario
de TikTok en enero de 2025; un video del 13/1/2025 con ese audio llegó a 7 millones de vistas; Tung Tung Tung Sahur
tiene origen indonesio: "tung tung" imita los tambores (kentungan) que despiertan a la gente para el sahur, la comida
antes del amanecer en Ramadán; creado en febrero de 2025. El juego de Roblox Steal a Brainrot es de Do Big Studios."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIOS DE ROBLOX", lines=[("¿DE DÓNDE", "w"), ("SALIERON LOS", "w"), ("BRAINROTS?", "y")],
         sizes=(160, 130, 170), icon="question", dur=3.6),
    dict(type="hook", kicker="ENERO DE 2025", lines=[("NO NACIERON", "w"), ("EN ROBLOX", "r")], sizes=(150, 170),
         icon="ghost", dur=4.0, source="Wikipedia (Italian brainrot)"),
    dict(type="stat", value=7000000, label="DE VISTAS", sub="un tiburón con zapatillas en TikTok",
         dur=4.2, source="Wikipedia (Italian brainrot), video del 13/1/2025"),
    dict(type="versus", title="LA VERDAD", left=("¿ITALIANOS?", "NO"), right=("¿MEMES CON IA?", "SÍ"),
         dur=4.4, source="Wikipedia (Italian brainrot)"),
    dict(type="change", name="TUNG TUNG TUNG SAHUR", label="¿DE DÓNDE VIENE?", before="¿ROBLOX?", after="INDONESIA",
         up=True, note="imita tambores que suenan en Ramadán", dur=4.2, source="Wikipedia (Italian brainrot)"),
    dict(type="question", q=["¿CUÁL ES TU", "BRAINROT FAVORITO?"], options=["TRALALERO", "TUNG TUNG"], dur=3.8),
    dict(type="outro", dur=3.0),
], title="de-donde-salieron-los-brainrots", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
