"""Entry for the make.fun bounty "Lock the Character, Lock the Look".

Writes the entry text (a character-consistency workflow for Nara) to
entry.txt in the output directory given by MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = """LOCK-THE-LOOK (Nara: teal bob+left clip, amber eyes, mole under right eye, cream hoodie, red sneakers, 4-head proportions)
1 REF: front/side/back, 6 expressions, palette #0E7C7B/#F4E9D8/#D64541 -> REF.png; never rebuild identity from text alone.
2 ANCHORS (verbatim every shot): "Nara, teal bob, left clip, amber eyes, mole under right eye, cream hoodie, red sneakers, same face/proportions."
3 SHOT: "[anchors]+[action]+[place], [shot], [camera], [light], flat 2D clean lineart --seed 4217 --ref REF.png; negative: extra fingers, outfit/hair change, face morph, text."
4 CONTINUITY: fixed seed + ref/LoRA/adapter each shot; lock wardrobe/props/bg; match-on-action cuts; shot log.
5 SOUND: one voice (young female, warm, pitch+2); dialogue first, lip-sync to waveform; music -18dB under voice.
6 QC: upscale2x, 24fps, deflicker, check hands/eyes/outfit vs REF; export 1080x1920 H.264 -14LUFS.
FIX: drift->raise ref weight; outfit change->repeat wardrobe anchor; lip-sync->re-time waveform."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Write the entry exactly as-is: no trailing newline is added.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
