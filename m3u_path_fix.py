#!/usr/bin/env python3
"""Rewrite track paths in .m3u/.m3u8 playlists so they work on another device.

For every non-comment line: replace the old location prefix with the new one and
turn backslashes into forward slashes. Lines starting with # (like #EXTINF) are left alone.
Originals are kept as FILE.bak unless --no-backup is given.
"""
import argparse
import glob
import os
import shutil
import sys


def fix_line(line, old, new, flip=True):
    if not line.strip() or line.lstrip().startswith("#"):
        return line
    body = line.rstrip("\r\n")
    end = line[len(body):]
    if flip:
        body = body.replace("\\", "/")
        old = old.replace("\\", "/")
    if old and body.lower().startswith(old.lower()):
        body = new + body[len(old):]
    return body + end


def fix_text(text, old, new, flip=True):
    return "".join(fix_line(l, old, new, flip) for l in text.splitlines(keepends=True))


def process(path, old, new, dry, backup):
    with open(path, "rb") as f:
        raw = f.read()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw.decode("utf-8-sig", errors="replace") if (bom or path.lower().endswith(".m3u8")) else raw.decode("latin-1")
    enc = "utf-8" if (bom or path.lower().endswith(".m3u8")) else "latin-1"
    out = fix_text(text, old, new)
    if out == text:
        return False
    if not dry:
        if backup:
            shutil.copy2(path, path + ".bak")
        with open(path, "wb") as f:
            f.write((b"\xef\xbb\xbf" if bom else b"") + out.encode(enc, errors="replace"))
    return True


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--old", required=True, help="old location prefix, e.g. 'D:\\Music'")
    ap.add_argument("--new", required=True, help="new prefix, e.g. '/storage/emulated/0/Music'")
    ap.add_argument("--folder", default=".", help="folder with playlists (default: current)")
    ap.add_argument("--dry-run", action="store_true", help="show what would change, write nothing")
    ap.add_argument("--no-backup", action="store_true")
    a = ap.parse_args(argv)
    files = sorted(glob.glob(os.path.join(a.folder, "*.m3u")) + glob.glob(os.path.join(a.folder, "*.m3u8")))
    changed = 0
    for p in files:
        if process(p, a.old, a.new, a.dry_run, not a.no_backup):
            changed += 1
            print(("would change " if a.dry_run else "changed ") + p)
    print("%d playlist(s) found, %d %s" % (len(files), changed, "would change" if a.dry_run else "changed"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
