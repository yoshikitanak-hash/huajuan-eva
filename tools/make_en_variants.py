"""Build English variants from the five base themes."""
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
VARIANTS = {
    "tape": [
        "Endless Summer",
        "Flip the tape. Summer is still playing."
    ],
    "fortress": [
        "Fortress City",
        "The towers light up in the distance."
    ],
    "winter": [
        "Winter in Red",
        "Pigeons rise as the streetlights come on."
    ],
    "autumn": [
        "Autumn Memories",
        "A maple leaf breaks the reflection."
    ],
    "school": [
        "After School",
        "The bell has rung. Light lingers by the window."
    ]
}
for base, (name, tagline) in VARIANTS.items():
    src, dst = ROOT / "themes" / base, ROOT / "themes" / f"{base}-en"
    dst.mkdir(exist_ok=True)
    theme = json.loads((src / "theme.json").read_text(encoding="utf-8"))
    theme.update({
        "id": theme["id"] + "-en",
        "name": name,
        "tagline": tagline,
        "projectPrefix": "Project · ",
        "projectLabel": "Choose a project",
    })
    (dst / "theme.json").write_text(json.dumps(theme, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    for f in ("theme.css", theme["image"]):
        shutil.copyfile(src / f, dst / f)
    print(dst.name, theme["id"])
