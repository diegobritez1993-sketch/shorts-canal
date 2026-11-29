"""Duo Bloxyy · 2026-11-29 18:00 · Misterios y leyendas · VOZ IA + MISTERIO
Fuente: ESET (blog "Looking for Free Robux? Here's What's Real and What's a Scam"): cita a Roblox: "There is no such thing
as free Robux or subscription offers, tricks, or codes"; los "generadores" piden tu usuario, encuestas o descargar
programas (para robar la cuenta / datos / instalar código malicioso); las promos reales nunca piden la contraseña ni el
código de verificación en dos pasos. Formas reales: comprar Robux (web, compu, tarjetas de regalo) o ganarlos creando.
Se cuenta como "mito/leyenda de internet" y con la verdad al final. No se muestran links ni sitios."""
from _base import *
ep = Episode([
    dict(type="alert", lines=[("EL GENERADOR", "w"), ("DE ROBUX", "r")], sizes=(120, 160), sub="¿EXISTE DE VERDAD?", dur=3.8,
         vo="Dicen que existe un generador de Robux gratis."),
    dict(type="hook", kicker="EL MITO DICE", lines=[("ROBUX", "y"), ("INFINITOS", "y"), ("EN UN MINUTO", "w")],
         sizes=(170, 150, 120), icon="ghost", dur=4.0, vo="Robux infinitos, en un minuto. Suena increíble."),
    dict(type="list", title="PERO TE PIDEN", items=["TU USUARIO", "TU CONTRASEÑA", "DESCARGAR ALGO", "HACER ENCUESTAS"],
         icons=["alert", "lock", "alert", "question"], step=0.6, dur=5.0, source="ESET",
         vo="Pero te piden tu usuario, tu contraseña, o descargar algo raro."),
    dict(type="hook", kicker="LA VERDAD", lines=[("NO EXISTEN", "r"), ("LOS ROBUX", "w"), ("GRATIS", "w")],
         sizes=(160, 130, 150), icon="check", dur=4.2, source="Roblox, citado por ESET",
         vo="La verdad: Roblox dice que los Robux gratis no existen."),
    dict(type="hook", kicker="ES UNA TRAMPA", lines=[("PARA ROBARTE", "w"), ("LA CUENTA", "y")],
         sizes=(130, 170), icon="lock", dur=4.0, source="ESET",
         vo="Es una trampa para robarte la cuenta. Nunca des tu contraseña."),
    dict(type="question", q=["¿ALGUNA VEZ", "TE QUISIERON ENGAÑAR?"], options=["SÍ", "NUNCA"], dur=4.4,
         vo="¿Alguna vez te quisieron engañar así? Contalo."),
    dict(type="outro", dur=3.0),
], title="el-mito-de-los-robux-gratis", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
