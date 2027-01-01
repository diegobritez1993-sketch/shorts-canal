"""Duo Bloxyy · 2027-01-01 16:00 · Secretos (Studio) · VOZ IA + ASMR
Fuentes: Roblox Creator Hub, clase ClickDetector (create.roblox.com/docs/reference/engine/classes/ClickDetector):
funciona dentro de una BasePart, Model o Folder; evento MouseClick con clic izquierdo, toque en pantallas táctiles o botón
A del control; el personaje tiene que estar dentro de MaxActivationDistance (en studs); MouseHoverEnter/Leave al pasar el
cursor; CursorIcon para cambiar el cursor. Valor por defecto de MaxActivationDistance = 32 (robloxapi.github.io, ref. de la API)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="ROBLOX STUDIO", lines=[("HACÉ UN", "w"), ("BOTÓN QUE", "w"), ("SE CLICKEA", "y")],
         sizes=(150, 150, 170), icon="cube", dur=3.6,
         vo="¿Querés una pieza que haga algo al tocarla?"),
    dict(type="list", title="PASO A PASO", items=["ELEGÍ UNA PIEZA", "+ CLICKDETECTOR", "SCRIPT: MOUSECLICK"],
         icons=["cube", "up", "star"], step=0.9, dur=4.8, source="Roblox Creator Hub · ClickDetector",
         vo="Elegí una pieza, tocá el más, agregá Clic Ditéctor, y un script con Maus Clic."),
    dict(type="stat", value=32, suffix=" STUDS", label="DISTANCIA MÁXIMA", sub="MaxActivationDistance, por defecto",
         dur=4.2, source="Referencia de la API de Roblox · ClickDetector",
         vo="Por defecto funciona hasta treinta y dos studs de distancia."),
    dict(type="versus", title="FUNCIONA EN", left=("CON CLIC", "PC"), right=("CON TOQUE", "CELU"),
         dur=4.0, source="Roblox Creator Hub · ClickDetector",
         vo="En la compu con un clic, en el celu con un toque."),
    dict(type="hook", kicker="IDEA", lines=[("UNA PUERTA", "w"), ("QUE SE ABRE", "y"), ("CON UN CLIC", "w")],
         sizes=(140, 150, 140), icon="lock", dur=3.8,
         vo="Idea: una puerta secreta que se abre con un clic."),
    dict(type="question", q=["¿QUÉ BOTÓN", "HARÍAS VOS?"], options=["PUERTA", "TRAMPA"], dur=3.6,
         vo="¿Qué botón harías vos? Dejalo en los comentarios."),
    dict(type="outro", dur=3.0),
], title="un-boton-que-se-clickea", audio="asmr")
if __name__ == "__main__": main(ep)
