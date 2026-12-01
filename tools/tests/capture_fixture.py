"""Synthetic review attestations for tests only; never used for real captures."""
import hashlib


def approve_fixture(manifest, folder):
    for asset in manifest["assets"]:
        asset["visual_review"] = {
            "state": "normal",
            "sha256": hashlib.sha256((folder / asset["path"]).read_bytes()).hexdigest(),
            "url": manifest["url"],
            "cookie": "absent",
            "overlay": "absent",
            "note": "synthetic test fixture, not a real website",
        }
    return manifest
