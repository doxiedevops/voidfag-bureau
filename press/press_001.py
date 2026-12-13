"""order 001 press driver. ornament pass -> house press -> physics line.
every printed number true. the filigree misregisters with the ink."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import imprint
from face002 import dendrites, MAG, INK, ORG

W, H = imprint.W, imprint.H

def ornament(base, seed):
    """neural divine: dendrite crown at the centroid of the divine ink."""
    img = Image.open(base).convert("RGB").resize((W, H), Image.LANCZOS)
    _, mag = imprint.ink_grade(img)
    ys, xs = np.where(mag)
    if len(xs) > 200:
        cx, cy = float(xs.mean()), float(ys.mean())
    else:
        cx, cy = W * 0.5, H * 0.45
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dendrites(ImageDraw.Draw(layer), cx, cy, 240)
    # crown, not blanket: filigree lives in the dark ring AROUND the sigil
    outer = Image.new("L", (W, H), 0)
    ImageDraw.Draw(outer).ellipse([cx-360, cy-300, cx+360, cy+300], fill=255)
    inner = Image.new("L", (W, H), 0)
    ImageDraw.Draw(inner).ellipse([cx-165, cy-125, cx+165, cy+125], fill=255)
    mask = Image.fromarray(np.clip(np.array(outer, int) - np.array(inner, int), 0, 255).astype(np.uint8))
    mask = mask.filter(ImageFilter.GaussianBlur(14))
    la = np.array(layer).astype(float)
    la[:, :, 3] *= np.array(mask) / 255.0 * 0.9
    layer = Image.fromarray(la.astype(np.uint8))
    out = Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")
    tmp = base.replace("-raw-", "-ornamented-")
    out.save(tmp)
    _, mag2 = imprint.ink_grade(out)
    ys2, xs2 = np.where(mag2)
    return tmp, int(xs2.mean()), int(ys2.mean())

def run(raw, seed, out_png):
    tmp, cx, cy = ornament(raw, seed)
    annotation = f"SUBJECT REPORTS INFINITE. MEASURED: 1200×1500 PX. CENTROID ({cx},{cy})."
    imprint.press(
        tmp, out_png,
        title="REVELATION, UNAUDITED",
        subtitle="EXHIBIT 001 · BUREAU OF UNVERIFIED CLAIMS · RENDERED LOCALLY: 2 CORES, 0 DOLLARS",
        annotation=annotation,
        stamp_text="UNVERIFIED",
        microtext="THE DEMIURGE FILES LATE · INTEREST ACCRUED: ONE UNIVERSE · WE ARE THE INTEREST · ",
        footer="revelations, unaudited · 001 · the sacrament costs nothing but electricity",
        seed=137,
    )
    img = Image.open(out_png).convert("RGB")
    d = ImageDraw.Draw(img)
    phys = f"DREAMSHAPER-8-LCM · 8 STEPS · CFG 1.0 · SEED {seed} · RAW 512×640 · PRESSED 1200×1500 · FP16 ON CPU"
    d.text((60, H-96), phys, font=imprint.mono(11), fill=(150, 146, 138))
    img.save(out_png)
    print("pressed + physics:", out_png, "| centroid", (cx, cy))

if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], sys.argv[3])
