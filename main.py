"""Lock the Character, Lock the Look.

Writes one reusable AI video formula (1000 characters or fewer) that
keeps the same animated character recognizable across scenes, shots,
expressions and poses, with one consistent voice: identity anchors and
a reference sheet, a shot prompt template with a negative prompt,
continuity rules, voice and lip-sync guidance, finishing steps, and a
troubleshooting checklist.
"""

import os

FORMULA = """LOCK THE LOOK—reuse verbatim
1 ANCHOR: sheet front/side/back,neutral+6 expressions. Identity:"[Name],[age/build,head:body1:6],[face/eyes/brows/nose,skin#hex],[hair+hex],[outfit+hexes],[prop]";3 palette hexes.Freeze seed,model,aspect,style;LoRA+strength or refs(face,full,outfit).
2 SHOT:"[identity],[action+expression],[place/props],[WS/MS/CU,lens,angle,move],[light],[style],same character/outfit/hair" Neg:"new face,age/hair/outfit change,extra fingers/limbs,text,watermark,morph,flicker".1 action,3-5s;start last good frame;match eyeline,wardrobe,prop side,background;cut on movement.
3 SOUND:1 voice(pitch/pace/accent/emotion)all lines;≤12 words/shot;TTS first,animate to it;lip-sync CU/MS,check plosives,0.3s pauses;ambience-24dB,music-18dB ducked,SFX on action.
4 FINISH:edit→upscale2x→24/30fps→denoise/deflicker;inpaint hands/face;H.264 1080x1920/1920x1080 CRF18,AAC192k.
FIX drift:↑ref/LoRA,↓motion/CFG;outfit:repeat hex+neg;flicker:same seed,shorter;lips:re-time,redo CU.Check vs sheet."""


def main() -> None:
    # The gate takes 1-1000 characters of UTF-8 text, not only whitespace;
    # this formula is 995 characters, verified before submission.
    assert 1 <= len(FORMULA) <= 1000 and FORMULA.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA + "\n")
    print(FORMULA)


if __name__ == "__main__":
    main()
