"""Monta a saída offline com as revisões selecionadas pelo workflow."""

import hashlib
import json
from pathlib import Path
import shutil
import zipfile
from xml.etree import ElementTree

root = Path(__file__).resolve().parents[1]
dist = root / "build" / "pages"
if dist.exists():
    raise SystemExit("Use uma saída nova em build/pages.")
shutil.copytree(root / "public", dist)
batch = root.parent / "cdn/public/nexo/1.0.0"
guide = root.parent / "docs_site/marca/1.0.0/manual-nexo.pdf"
out = dist / "nexo/1.0.0"
out.mkdir(parents=True)
manifest = batch / "manifest.json"
files = json.loads(manifest.read_bytes())["files"]
assert len(files) == 212
assert (
    hashlib.sha256(guide.read_bytes()).hexdigest()
    == "3f81555163b668a721e617c9c7a13f7549c049b51ac80ec956c639e0bdd82a10"
)
shutil.copy(guide, out)
shutil.copy(manifest, out)
with zipfile.ZipFile(out / "appmite-nexo.zip", "w", zipfile.ZIP_DEFLATED) as kit:
    kit.write(guide, guide.name)
    kit.write(manifest, manifest.name)
    kit.write(dist / "favicon.ico", "favicon.ico")
    for name, meta in files.items():
        assert Path(name).name == name
        data = (batch / "web" / name).read_bytes()
        assert hashlib.sha256(data).hexdigest() == meta["sha256"]
        if name.endswith(".svg"):
            assert ElementTree.fromstring(data).tag.endswith("}svg")
        else:
            assert data.startswith(b"\x89PNG") and int.from_bytes(
                data[16:20], "big"
            ) == int(name[:-4].split("-")[-1])
        (out / name).write_bytes(data)
        kit.writestr(name, data)
print("Manual, pacote e", len(files), "imagens conferidos.")
