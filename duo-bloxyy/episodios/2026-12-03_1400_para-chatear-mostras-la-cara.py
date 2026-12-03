"""Duo Bloxyy · 2026-12-03 14:00 · Cosas que no sabías · VOZ IA + MÚSICA
Fuentes: Roblox Newsroom (7/1/2026) "Roblox age checks required to chat": desde el 7/1/2026 el control de edad para usar el
chat se aplica en todo el mundo (en dic. 2025 arrancó en Australia, Nueva Zelanda y Países Bajos); estimación facial de edad
(proveedor Persona); "images and video used for Facial Age Estimation are deleted immediately after they've been securely
processed"; "By default, users in each age group can chat with users in the groups directly above and below theirs".
Roblox Newsroom (18/11/2025): grupos "Under 9, 9-12, 13-15, 16-17, 18-20, or 21+"; "Age checks are completely optional;
however, features like chat will not be accessible unless the age check is complete"."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="COSAS QUE NO SABÍAS", lines=[("PARA CHATEAR", "w"), ("EN ROBLOX", "w"), ("MOSTRÁS LA CARA", "y")],
         sizes=(130, 130, 120), icon="chat", dur=3.8,
         vo="Para chatear en Roblox, ahora tenés que mostrar la cara."),
    dict(type="hook", kicker="DESDE ENERO DE 2026", lines=[("CONTROL", "w"), ("DE EDAD", "y"), ("EN TODO EL MUNDO", "w")],
         sizes=(140, 160, 110), icon="clock", dur=5.0, source="Roblox Newsroom, 7/1/2026",
         vo="Desde enero de dos mil veintiséis, Roblox pide un control de edad en todo el mundo."),
    dict(type="list", title="TE PONE EN 1 DE 6 GRUPOS", items=["MENOS DE 9", "9 A 12  ·  13 A 15", "16 A 17  ·  18 A 20", "21 O MÁS"],
         icons=["star", "cube", "trophy", "check"], step=0.6, dur=5.0, source="Roblox Newsroom, nov. 2025",
         vo="La cámara estima tu edad y te pone en uno de seis grupos."),
    dict(type="hook", kicker="¿Y LA IMAGEN?", lines=[("SE BORRA", "g"), ("APENAS", "w"), ("LA ANALIZAN", "w")],
         sizes=(170, 130, 130), icon="lock", dur=4.0, source="Roblox Newsroom, 2026",
         vo="Y la imagen se borra apenas la analizan."),
    dict(type="hook", kicker="LA REGLA", lines=[("CHATEÁS CON", "w"), ("TU GRUPO Y", "w"), ("LOS DE AL LADO", "y")],
         sizes=(130, 130, 125), icon="chat", dur=4.4, source="Roblox Newsroom, 2026",
         vo="Chateás con tu grupo y con los de al lado. Nada más."),
    dict(type="question", q=["¿YA HICISTE", "EL CONTROL?"], options=["SÍ", "TODAVÍA NO"], dur=4.0,
         vo="¿Vos ya lo hiciste? Comentá."),
    dict(type="outro", dur=3.0),
], title="para-chatear-mostras-la-cara", audio="musica")
if __name__ == "__main__": main(ep)
