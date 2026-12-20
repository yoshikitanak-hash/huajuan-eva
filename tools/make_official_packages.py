"""Build Dream Skin official-format theme packages (with manifest.json) for dreamskin.cc.

Usage: python tools/make_official_packages.py
Reads themes/<id>/ and writes packages/<id>.zip plus .sha256, using fixed entry
dates so repeated runs give identical bytes.
"""
import hashlib
import json
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CREATED_AT = "2026-12-20T00:00:00Z"
VERSION = "1.0.0"
MEDIA = {".json":"application/json",".css":"text/css",".webp":"image/webp",".txt":"text/plain"}
LICENSE_TXT = ((ROOT / "LICENSE-ART.md").read_text(encoding="utf8") + "\n" + (ROOT / "LICENSE").read_text(encoding="utf8")).encode()
def entry(name, data):
    return {"path": name, "mediaType": MEDIA[pathlib.Path(name).suffix], "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest()}


def build(theme_dir):
    theme = json.loads((theme_dir / "theme.json").read_text(encoding="utf-8"))
    payload = {
        "theme.json": (theme_dir / "theme.json").read_bytes(),
        "theme.css": (theme_dir / "theme.css").read_bytes(),
        theme["image"]: (theme_dir / theme["image"]).read_bytes(),
        "LICENSE.txt": LICENSE_TXT,
    }
    manifest = {
        "packageVersion": 1,
        "themeId": theme["id"],
        "version": VERSION,
        "skinApiVersion": 1,
        "minClientVersion": "1.5.19",
        "platforms": ["windows", "macos"],
        "capabilities": ["background", "tokens", "safe-css"],
        "publisher": {"id": "yoshikitanak-hash", "displayName": "画卷 Huajuan"},
        "license": "LicenseRef-FanArt AND MIT",
        "provenance": {"aiGenerated": True, "summary": "Unofficial Evangelion fan art generated with OpenAI image generation from user-provided visual references. Artwork excluded from MIT."},
        "files": [entry(name, data) for name, data in payload.items()],
        "createdAt": CREATED_AT,
    }
    out = ROOT / "packages" / f"{theme_dir.name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in [("manifest.json", (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")),
                           *payload.items()]:
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 20, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, data)
    digest = hashlib.sha256(out.read_bytes()).hexdigest()
    (ROOT / "packages" / f"{theme_dir.name}.zip.sha256").write_text(f"{digest}  {out.name}\n", encoding="utf-8", newline="\n")
    print(out.name, out.stat().st_size, digest[:16])


for d in sorted((ROOT / "themes").iterdir()):
    build(d)
