"""Duo Bloxyy · 2026-12-27 18:00 · Misterios (resueltos) · VOZ IA + MISTERIO
Fuente: Roblox DevForum "Your Name Color in Chat — History and How It Works": el color del nombre en el chat no es al azar
ni se guarda en el servidor: se calcula con las letras del nombre de usuario (el nombre es la "semilla" y el color el
resultado); hay 8 colores (Bright red, Bright blue, Earth green, Bright violet, Bright orange, Bright yellow,
Light reddish violet, Brick yellow); es un código muy viejo (algunos tonos se retocaron después); no se puede elegir:
si cambiás tu nombre de usuario cambia el color; los creadores de cada juego sí pueden poner otros colores
(TextChatMessageProperties)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO", lines=[("¿POR QUÉ TU", "w"), ("NOMBRE SALE", "w"), ("DE COLOR?", "y")],
         sizes=(140, 140, 180), icon="chat", dur=3.6,
         vo="¿Por qué tu nombre sale de un color en el chat?"),
    dict(type="trivia", q=["¿DE QUÉ", "DEPENDE?"], options=["A) DE TU NIVEL", "B) DE TU NOMBRE", "C) AL AZAR"],
         answer=1, dur=7.0, source="Roblox DevForum · Your Name Color in Chat",
         vo="¿Depende de tu nivel, de tu nombre, o es al azar?"),
    dict(type="hook", kicker="LA VERDAD", lines=[("SE CALCULA", "w"), ("CON LAS LETRAS", "y"), ("DE TU NOMBRE", "w")],
         sizes=(140, 140, 140), icon="question", dur=4.2, source="Roblox DevForum · Your Name Color in Chat",
         vo="La verdad: se calcula con las letras de tu nombre de usuario."),
    dict(type="stat", value=8, label="COLORES POSIBLES", sub="rojo, azul, verde, violeta, naranja...", dur=4.0,
         source="Roblox DevForum · Your Name Color in Chat",
         vo="Hay solo ocho colores posibles. Siempre te toca el mismo."),
    dict(type="alert", lines=[("¿CAMBIÁS", "w"), ("TU NOMBRE?", "w"), ("CAMBIA EL COLOR", "y")], sizes=(130, 130, 110),
         sub="no se puede elegir", dur=4.2, source="Roblox DevForum · Your Name Color in Chat",
         vo="Si cambiás tu nombre de usuario, cambia el color. Elegirlo, no podés."),
    dict(type="question", q=["¿DE QUÉ COLOR", "SALE EL TUYO?"], options=["ROJO", "AZUL", "OTRO"], dur=3.8,
         vo="¿De qué color sale el tuyo? Comentá."),
    dict(type="outro", dur=3.0),
], title="el-color-de-tu-nombre", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
