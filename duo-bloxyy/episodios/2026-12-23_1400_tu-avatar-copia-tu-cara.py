"""Duo Bloxyy · 2026-12-23 14:00 · Historia · VOZ IA + MÚSICA
Fuentes: Roblox DevForum "Full Release of Dynamic Heads" (28/6/2022): "Facial Animation, formally known as Dynamic Heads,
is now released and out of beta" (cabezas con FaceControls y animaciones faciales; antes la cara era una calcomanía 2D).
Roblox DevForum "Animate your avatar with your movement" (1/8/2023, update 25/9/2023): con la cámara del dispositivo el
avatar con cabeza animada imita tus expresiones en tiempo real; primero 13+, desde el 25/9/2023 para todos los usuarios;
tienen que activarlo el juego (Enable Camera) y el usuario (Configuración → Privacidad); "Video from your camera never
leaves your device" / Roblox no graba ni guarda lo que capta la cámara."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("TU AVATAR", "w"), ("COPIA", "w"), ("TU CARA", "y")],
         sizes=(170, 170, 210), icon="cube", dur=3.6,
         vo="¿Sabías que tu avatar puede copiar tu cara?"),
    dict(type="change", name="LAS CARAS DE ROBLOX", label="JUNIO DE 2022", before="UN DIBUJO", after="SE MUEVEN", up=True,
         note="llegaron las caras animadas", dur=4.6, source="Roblox DevForum, 28/6/2022",
         vo="Antes la cara era un dibujo pegado. Desde dos mil veintidós, se mueve."),
    dict(type="hook", kicker="AGOSTO DE 2023", lines=[("CON LA CÁMARA", "w"), ("IMITA TUS", "w"), ("GESTOS", "y")],
         sizes=(130, 150, 210), icon="star", dur=4.2, source="Roblox DevForum, 1/8/2023",
         vo="En dos mil veintitrés, con la cámara, empezó a imitar tus gestos."),
    dict(type="list", title="PARA USARLO", items=["UNA CARA ANIMADA", "ACTIVARLO EN PRIVACIDAD", "UN JUEGO CON CÁMARA"],
         icons=["cube", "lock", "check"], step=0.8, dur=5.0, source="Roblox DevForum, 25/9/2023",
         vo="Necesitás una cara animada, activarlo en privacidad y un juego que lo permita."),
    dict(type="alert", lines=[("¿TE GRABA?", "w"), ("NO", "g")], sizes=(150, 220), sub="el video nunca sale de tu dispositivo",
         dur=4.2, source="Roblox DevForum, 1/8/2023",
         vo="¿Te graba? No. El video nunca sale de tu celu o compu."),
    dict(type="question", q=["¿LO PROBARÍAS", "CON TU CARA?"], options=["SÍ", "NO"], dur=3.8,
         vo="¿Y vos, lo probarías? Comentá."),
    dict(type="outro", dur=3.0),
], title="tu-avatar-copia-tu-cara", audio="musica")
if __name__ == "__main__": main(ep)
