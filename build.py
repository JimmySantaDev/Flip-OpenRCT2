#!/usr/bin/env python3
"""Build the SD card zip for this port.

Downloads the PortMaster zip pinned in port.lock, checks its SHA-256, drops
the x86_64 builds (the Flip only runs aarch64), and lays the Flip files from
files/ over it. Everything lands under "Roms/Ports (PORTS)/", so the zip
unpacks straight onto the root of the Flip's SD card.

No game data is downloaded or packaged. The owner adds their own copy.

Usage: build.py [--out FILE]
"""

import argparse
import hashlib
import io
import os
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
PREFIX = "Roms/Ports (PORTS)/"


def pin():
    with open(os.path.join(HERE, "port.lock"), encoding="utf-8") as f:
        for line in f:
            line = line.split("#", 1)[0].strip()
            if line:
                sha, url = line.split()
                return sha, url
    sys.exit("port.lock has no pin")


def fetch(sha, url):
    cache = os.path.join(HERE, ".cache")
    os.makedirs(cache, exist_ok=True)
    path = os.path.join(cache, os.path.basename(url).replace(".zip", "") + "-" + sha[:12] + ".zip")
    if not os.path.exists(path):
        print("download " + url, file=sys.stderr)
        with urllib.request.urlopen(url) as r, open(path + ".part", "wb") as f:
            f.write(r.read())
        os.replace(path + ".part", path)
    with open(path, "rb") as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if got != sha:
        os.remove(path)
        sys.exit("SHA-256 %s does not match the pin %s" % (got, sha))
    return data


def flip_files():
    root = os.path.join(HERE, "files")
    for base, _dirs, files in os.walk(root):
        for name in files:
            full = os.path.join(base, name)
            yield os.path.relpath(full, root).replace(os.sep, "/"), full


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(
        HERE, "dist", os.path.basename(HERE.rstrip("/")) + ".zip"))
    args = ap.parse_args()
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)

    sha, url = pin()
    ours = dict(flip_files())
    tmp = args.out + ".part"
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as out:
        with zipfile.ZipFile(io.BytesIO(fetch(sha, url))) as z:
            for info in z.infolist():
                name = info.filename
                if info.is_dir() or "x86_64" in name or name in ours:
                    continue
                out.writestr(PREFIX + name, z.read(info))
        for name, full in sorted(ours.items()):
            out.write(full, PREFIX + name)
    os.replace(tmp, args.out)
    print(args.out)


if __name__ == "__main__":
    main()
