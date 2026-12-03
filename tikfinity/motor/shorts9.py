import sys
import shorts
from shorts import hook, outro
from long9 import shot, C_USER, I_TTS, I_SND, I_ALL, I_HDR, O_TEST, L_TEST, L_MISMATCH

def lst(title, items, dur, marks=None):
    d = {"kind": "list", "title": title, "dur": dur, "items": items,
         "times": [0.6 + 0.8 * k for k in range(len(items))]}
    if marks: d["marks"] = marks
    return d

shorts.SHORTS.update({
    "s30_checklist": ("TikFinity · Checklist del live", [
        hook("ANTES DEL LIVE", "Revisá estas", "4 cosas", "Tu checklist de TikFinity"),
        shot("config", "1", "Tu usuario", [
            (C_USER, "Tu nombre de TikTok tal cual, sin el @.", 3.5),
        ], 5.5),
        shot("obs", "2", "OBS", [
            (O_TEST, "«Probar Conexión» antes de salir, no durante.", 3.5),
        ], 5.5),
        lst("3 y 4", ["Test a metas y overlays", "Live primero, TikFinity después"], 5.5, ["3", "4"]),
        outro(),
    ]),
    "s31_audio_obs": ("TikFinity · Audio en OBS", [
        hook("TIKFINITY + OBS", "¿Nadie escucha", "tus alertas?", "Se ven pero no se oyen: falta esto"),
        shot("inicio", "PRIMERO", "Que estén habilitadas", [
            (I_SND, "Sound Alerts con «Habilitado» tildado.", 3.5),
            (I_TTS, "Y lo mismo en TTS (texto a voz).", 3.5),
        ], 8.5),
        lst("En OBS", ["Fuentes → botón +", "Captura de audio de aplicación", "Elegí el navegador o la app de TikFinity"],
            7.0, ["1", "2", "3"]),
        outro(),
    ]),
    "s32_ensayo": ("TikFinity · Ensayo del live", [
        hook("TIKFINITY", "Ensayá tu live", "sin estar en vivo", "El botón que casi nadie usa"),
        shot("likes", "ANTES DE SALIR", "El botón Test", [
            (L_TEST, "«Test» dispara una prueba del widget.", 3.5),
            (L_MISMATCH, "Así ves errores antes que tu público.", 3.5),
        ], 8.5),
        lst("Ensayo general", ["Test en cada overlay", "Probá el TTS y las alertas", "Mirá que se vea y se escuche"],
            7.0, ["✓"] * 3),
        outro(),
    ]),
    "s33_audio_live_studio": ("TikFinity · Audio en LIVE Studio", [
        hook("TIKTOK LIVE STUDIO", "Que se escuche", "TikFinity", "El truco del ojito"),
        lst("En LIVE Studio", ["Pegá el link de TikFinity como Enlace", "Ocultá esa fuente con el ojo",
                               "O mandala al fondo de todo", "El sonido sigue saliendo"], 8.5, ["1", "2", "o", "✓"]),
        shot("inicio", "Y ANTES", "Habilitá el audio", [
            (I_ALL, "En Acceso Rápido: TTS y Sound Alerts habilitados.", 4.0),
        ], 6.5),
        outro(),
    ]),
})

if __name__ == "__main__":
    for n in sys.argv[1:]:
        shorts.render(n, list(shorts.SHORTS).index(n) + 1)
