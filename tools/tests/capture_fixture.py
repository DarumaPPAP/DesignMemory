"""Synthetic review attestations for tests only; never used for real captures."""
import hashlib
from PIL import Image


def approve_fixture(manifest, folder):
    for asset in manifest["assets"]:
        with Image.open(folder / asset["path"]) as im:
            w,h=im.size
        asset.setdefault("viewport",{"width":w,"height":h})
        asset.setdefault("scroll",{"y":0,"document_height":h})
        asset["visual_review"] = {
            "state": "normal",
            "sha256": hashlib.sha256((folder / asset["path"]).read_bytes()).hexdigest(),
            "url": manifest["url"],
            "cookie": "absent",
            "overlay": "absent",
            "note": "synthetic test fixture, not a real website",
        }
    return manifest
