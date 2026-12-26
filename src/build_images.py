from PIL import Image
import os, json

src = "/downloads"
out = "/workspace/nour-site/assets/img"
os.makedirs(out, exist_ok=True)

# key: (crop_bottom_pct, crop_top_pct, widths)
plan = {
    "11": (0.075, 0.000, [640, 960, 1280]),
    "18": (0.070, 0.000, [480, 720]),
    "17": (0.060, 0.000, [480, 720, 928]),
    "13": (0.075, 0.000, [640, 960, 1280]),
    "12": (0.060, 0.000, [480, 720]),
    "08": (0.330, 0.000, [480, 720]),
    "07": (0.060, 0.000, [480, 720]),
    "03": (0.060, 0.000, [480, 720]),
    "14": (0.070, 0.120, [420, 576]),
}

manifest = {}
for k, (cb, ct, widths) in plan.items():
    p = f"{src}/{k}-Nour-Ramzy.jpg"
    im = Image.open(p).convert("RGB")
    w, h = im.size
    top = int(h * ct)
    bot = h - int(h * cb)
    im = im.crop((0, top, w, bot))
    W, H = im.size
    entries = []
    for tw in widths:
        tw = min(tw, W)
        th = round(H * tw / W)
        r = im.resize((tw, th), Image.LANCZOS)
        fn = f"nour-{k}-{tw}.webp"
        r.save(os.path.join(out, fn), "WEBP", quality=84, method=6)
        entries.append({"file": fn, "w": tw, "h": th, "kb": round(os.path.getsize(os.path.join(out, fn)) / 1024, 1)})
    manifest[k] = {"w": W, "h": H, "variants": entries}
    print(k, W, H, [(e["w"], e["h"], e["kb"]) for e in entries])

json.dump(manifest, open("/workspace/nour-site/src/img-manifest.json", "w"), ensure_ascii=False, indent=1)
print("total kb", sum(f["kb"] for m in manifest.values() for f in m["variants"]))
