"""Duo Bloxyy · 2026-12-19 20:00 · Secretos · SOLO TEXTO + MÚSICA
Fuente: Roblox Help "What are screenshots on Roblox?" (Capturas): dentro de un juego abrís el menú (arriba a la
izquierda) → Captures; aparece un ícono de captura a la derecha y lo tocás. Se quitan la interfaz, los nombres sobre
los avatares y los alias. Se guardan en la app; con el ícono de guardar van a la galería (celu) o a "Imágenes" (compu).
Si desinstalás Roblox se borran las capturas no guardadas. Compartir: solo celular y 13+. Compu y celular."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE ROBLOX", lines=[("SACÁ FOTOS", "w"), ("SIN EL MENÚ", "y"), ("EN PANTALLA", "w")],
         sizes=(150, 160, 130), icon="star", dur=3.4),
    dict(type="list", title="CÓMO SE HACE", items=["1. ABRÍ EL MENÚ", "2. TOCÁ «CAPTURAS»", "3. TOCÁ EL BOTÓN"],
         icon="check", dur=4.6, source="Roblox Help (Capturas)"),
    dict(type="list", title="SE BORRA SOLO", items=["EL MENÚ", "LOS NOMBRES", "LOS APODOS"],
         icons=["cube", "chat", "lock"], dur=4.4, source="Roblox Help (Capturas)"),
    dict(type="change", name="TUS FOTOS", label="TOCÁ «GUARDAR»", before="EN LA APP", after="GALERÍA", up=True,
         dur=4.2, source="Roblox Help (Capturas)"),
    dict(type="alert", lines=[("OJO", "r"), ("SI BORRÁS ROBLOX", "w")], sizes=(150, 110),
         sub="se pierden las que no guardaste", dur=4.0, source="Roblox Help (Capturas)"),
    dict(type="question", q=["¿QUÉ FOTO", "SACARÍAS?"], options=["UN PAISAJE", "CON AMIGOS"], dur=3.6),
    dict(type="outro", dur=3.0),
], title="saca-fotos-sin-el-menu", audio="musica")
if __name__ == "__main__": main(ep)
