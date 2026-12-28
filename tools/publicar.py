"""Monta a saÃ­da offline com as revisÃµes selecionadas pelo workflow."""

import hashlib
import json
from pathlib import Path
import shutil
import zipfile
from xml.etree import ElementTree

root = Path(__file__).resolve().parents[1]
dist = root / "build" / "pages"
if dist.exists():
    raise SystemExit("Use uma saÃ­da nova em build/pages.")
shutil.copytree(root / "public", dist)


def publish(slug, version, pdf_hash, archive_hash=None):
    batch = root.parent / "cdn/public" / slug / version
    guide = root.parent / "docs_site/marca" / version / f"manual-{slug}.pdf"
    out = dist / slug / version
    out.mkdir(parents=True)
    manifest = batch / "manifest.json"
    meta = json.loads(manifest.read_bytes())
    assert meta["product"] == slug and meta["version"] == version
    files = meta["files"]
    assert (
        len(files) == 212 and hashlib.sha256(guide.read_bytes()).hexdigest() == pdf_hash
    )
    shutil.copy(guide, out)
    shutil.copy(manifest, out)
    for name, item in files.items():
        assert Path(name).name == name
        data = (batch / "web" / name).read_bytes()
        assert hashlib.sha256(data).hexdigest() == item["sha256"]
        if name.endswith(".svg"):
            assert ElementTree.fromstring(data).tag.endswith("}svg")
        else:
            assert data.startswith(b"\x89PNG") and int.from_bytes(
                data[16:20], "big"
            ) == int(name[:-4].split("-")[-1])
        (out / name).write_bytes(data)
    bundle = out / f"appmite-{slug}.zip"
    if archive_hash:
        archive = guide.parent / bundle.name
        assert hashlib.sha256(archive.read_bytes()).hexdigest() == archive_hash
        shutil.copy(archive, bundle)
    else:
        with zipfile.ZipFile(bundle, "w", zipfile.ZIP_DEFLATED) as kit:
            kit.write(dist / "favicon.ico", "favicon.ico")
            for name in [guide.name, manifest.name, *files]:
                kit.write(out / name, name)
    with zipfile.ZipFile(bundle) as kit:
        assert len(kit.namelist()) == 215 and kit.testzip() is None
        for name in [guide.name, manifest.name, *files]:
            assert kit.read(name) == (out / name).read_bytes()
        for size in (16, 32, 48):
            assert kit.read(f"favicon-{size}.png") in kit.read("favicon.ico")
    print(slug, version, len(files), "imagens conferidas")


publish(
    "elitro",
    "2.0.0",
    "9a378fd9f63b4449508356c18fe688c9d0c19a04973a08434b77385c3836aebc",
)
publish(
    "nexo",
    "1.0.0",
    "3f81555163b668a721e617c9c7a13f7549c049b51ac80ec956c639e0bdd82a10",
    "6cadfa078c52de91595b8132a039cafdb27dbecda077450a73a68dee65571701",
)
