"""Duo Bloxyy · 2026-12-23 16:00 · Secretos (Studio) · SOLO TEXTO + ASMR
Fuentes: Roblox Creator Hub "Proximity prompts" (create.roblox.com/docs/ui/proximity-prompts): se pone dentro de la pieza,
modelo o Attachment (Explorer → botón ⊕ → ProximityPrompt); HoldDuration 0 = se activa al instante, si no hay que mantener
la tecla; MaxActivationDistance = distancia a la que aparece; RequiresLineOfSight true por defecto.
Roblox Engine API "ProximityPrompt": KeyboardKeyCode por defecto E, GamepadKeyCode ButtonX, ActionText "Interact".
robloxapi.github.io (ProximityPrompt): defaults HoldDuration 0, MaxActivationDistance 10."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("¿POR QUÉ", "w"), ("SIEMPRE ES", "w"), ("LA E?", "y")],
         sizes=(170, 160, 260), icon="question", dur=3.4),
    dict(type="hook", kicker="TECLA E · BOTÓN X", lines=[("SE LLAMA", "w"), ("PROXIMITY", "y"), ("PROMPT", "y")],
         sizes=(130, 170, 190), icon="chat", dur=3.6, source="Roblox Creator Hub (ProximityPrompt)"),
    dict(type="list", title="CÓMO PONERLO", items=["ELEGÍ UNA PIEZA", "TOCÁ EL + EN EXPLORER", "PROXIMITYPROMPT"],
         icons=["cube", "star", "check"], step=0.8, dur=4.6, source="Roblox Creator Hub \"Proximity prompts\""),
    dict(type="stat", title="APARECE A", value=10, label="STUDS", sub="MaxActivationDistance (lo podés cambiar)", dur=4.0,
         source="Roblox API (ProximityPrompt)"),
    dict(type="change", name="HOLDDURATION", label="¿TOCAR O MANTENER?", before="0 = TOCÁS", after="2 = MANTENÉS", up=True,
         note="segundos que hay que mantener la E", dur=4.4, source="Roblox Creator Hub \"Proximity prompts\""),
    dict(type="question", q=["¿QUÉ ABRIRÍAS", "CON LA E?"], options=["UNA PUERTA", "UN COFRE", "UN AUTO"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="por-que-siempre-es-la-e", audio="asmr")
if __name__ == "__main__": main(ep)
