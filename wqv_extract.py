#!/usr/bin/env python3
"""Extract Casio WQV wrist camera photos from Palm databases (.PDB).

    python wqv_extract.py FILE.PDB [FILE2.PDB ...] [-o OUTPUT_FOLDER]

Reads:
  * "WQVPalm Photos.PDB"   - WQV Palm (this project): WQV-1/2 and WQV-3/10
  * "WQVLinkDB.PDB"        - Casio WQV Link for Palm (WQV-1/2)
  * one PDB per photo      - Casio WQV Color Link for Palm (WQV-3/10)
  * "WQVPalm Journal.PDB"  - prints the WQV Palm log instead

Writes PNG files (WQV-1/2, 120x120 greyscale) and JPEG files (WQV-3/10, with
the watch's title and date turned into standard EXIF). No dependencies,
Python 3.8 or later.

HotSync puts the PDB files in the Backup folder of your HotSync user, e.g.
  Windows: Documents\\Palm OS Desktop\\<user>\\Backup\\  or  C:\\Program Files (x86)\\Palm\\<user>\\Backup\\
  macOS:   ~/Documents/Palm/Users/<user>/Backup/
"""
import argparse
import datetime as dt
import os
import struct
import sys
import zlib

MONO = 7229          # WQV Palm WQV-1/2 record: 24 title + 5 date + 7200 pixels
HEADER = 24          # WQV Palm record header: 'WQVP' kind model 0 0 name[16]
LINK_PIXELS = 36     # WQV Link record: pixels start here (7200 bytes, then a thumbnail)
PALM_EPOCH = dt.datetime(1904, 1, 1)


def read_pdb(path):
    data = open(path, "rb").read()
    if len(data) < 78:
        raise ValueError("too short to be a Palm database")
    name = data[:32].split(b"\0")[0].decode("latin-1")
    dbtype, creator = data[60:64], data[64:68]
    n = struct.unpack(">H", data[76:78])[0]
    offs = [struct.unpack(">I", data[78 + 8 * i:82 + 8 * i])[0] for i in range(n)]
    offs.append(len(data))
    return name, dbtype, creator, [data[offs[i]:offs[i + 1]] for i in range(n)]


def png_grey(w, h, px, text):
    def chunk(tag, d):
        return struct.pack(">I", len(d)) + tag + d + struct.pack(">I", zlib.crc32(tag + d) & 0xFFFFFFFF)
    raw = b"".join(b"\0" + px[y * w:(y + 1) * w] for y in range(h))
    t = b"".join(chunk(b"tEXt", k.encode() + b"\0" + v.encode("latin-1", "replace"))
                 for k, v in text.items() if v)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 0, 0, 0, 0)) + t
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def watch_date(p):
    """5 bytes from the watch: year-2000, month, day, hour, minute."""
    try:
        return dt.datetime(2000 + p[0], p[1], p[2], p[3], p[4])
    except (ValueError, IndexError):
        return None


def mono_png(pixels, high_first, title, when):
    """120x120 at 4 bits per pixel, 0 = white."""
    px = bytearray(120 * 120)
    for i in range(120 * 120):
        b = pixels[i // 2]
        nib = (b >> 4) if (i % 2 == 0) == high_first else (b & 0x0F)
        px[i] = 255 - nib * 17
    text = {"Title": title, "Software": "WQV Palm", "Source": "Casio WQV-1/WQV-2"}
    if when:
        text["Creation Time"] = when.strftime("%Y-%m-%d %H:%M")
    return png_grey(120, 120, bytes(px), text)


def exif(title, when, model):
    tags = []
    if title:
        tags.append((0x010E, title.encode("latin-1", "replace") + b"\0"))
    tags.append((0x010F, b"Casio\0"))
    tags.append((0x0110, f"WQV-{model}".encode() + b"\0"))
    if when:
        tags.append((0x0132, when.strftime("%Y:%m:%d %H:%M:%S").encode() + b"\0"))
    tags.sort()
    off = 8 + 2 + 12 * len(tags) + 4
    ent, extra = b"", b""
    for tag, v in tags:
        if len(v) <= 4:
            ent += struct.pack("<HHI", tag, 2, len(v)) + v.ljust(4, b"\0")
        else:
            ent += struct.pack("<HHII", tag, 2, len(v), off + len(extra))
            extra += v + (b"\0" if len(v) % 2 else b"")
    body = b"Exif\0\0" + b"II*\0" + struct.pack("<IH", 8, len(tags)) + ent + b"\0\0\0\0" + extra
    return b"\xff\xe1" + struct.pack(">H", len(body) + 2) + body


def fix_jpeg(data, model):
    """Replaces Casio's APP2 segment (title + date) with standard EXIF."""
    if data[:2] != b"\xff\xd8":
        return data, "", None
    i = 2
    while i + 4 <= len(data) and data[i] == 0xFF:
        m = data[i + 1]
        if m == 0xDA:
            break
        ln = (data[i + 2] << 8) | data[i + 3]
        if m == 0xE2:
            p = data[i + 4:i + 2 + ln]
            if len(p) >= 5:
                t = p[:-5]
                title = t.decode("latin-1").rstrip(" \0") if all(b < 0x80 for b in t) else ""
                when = watch_date(p[-5:])
                return data[:i] + exif(title, when, model) + data[i + 2 + ln:], title, when
            break
        i += 2 + ln
    return data, "", None


def strip_dblk(b):
    """WQV Color Link cuts its JPEGs with 8-byte "DBLK" block headers."""
    out, i = bytearray(), 0
    while i < len(b):
        if b[i:i + 4] == b"DBLK":
            i += 8
            continue
        out.append(b[i])
        i += 1
    return bytes(out)


def photos_from(path):
    """Yields (kind, image bytes, title, date, model) for every photo in a PDB."""
    name, dbtype, creator, recs = read_pdb(path)
    if creator == b"WQVp" and dbtype == b"LogT":
        sys.stdout.write(b"".join(recs).decode("latin-1"))
        return
    if creator == b"WQVp":
        for r in recs:
            if len(r) < HEADER or r[:4] != b"WQVP":
                continue
            kind, model, body = r[4], r[5], r[HEADER:]
            if kind == 1 and len(body) == MONO:
                title = body[:24].decode("latin-1").rstrip(" \0")
                when = watch_date(body[24:29])
                yield "png", mono_png(body[29:], False, title, when), title, when, 1
            elif kind == 2:
                img, title, when = fix_jpeg(body, model)
                yield "jpg", img, title, when, model
    elif creator == b"DPLA":
        for r in recs:
            if len(r) < LINK_PIXELS + 7200:
                continue
            secs = struct.unpack(">I", r[26:30])[0]
            when = PALM_EPOCH + dt.timedelta(seconds=secs) if secs else None
            yield "png", mono_png(r[LINK_PIXELS:LINK_PIXELS + 7200], True, "", when), "", when, 1
    else:
        data = b"".join(recs)
        start = data.find(b"\xff\xd8\xff")
        if start >= 0:
            img, title, when = fix_jpeg(strip_dblk(data[start:]), 3)
            yield "jpg", img, title or name, when, 3


def safe(s):
    s = "".join("-" if c in '<>:"/\\|?*' or ord(c) < 32 else c for c in s)
    return " ".join(s.split())[:40].strip(" .")


def main():
    ap = argparse.ArgumentParser(description="Extract Casio WQV photos from Palm PDB files.")
    ap.add_argument("files", nargs="+", help="PDB files")
    ap.add_argument("-o", "--output", default="wqv_photos", help="output folder (default: wqv_photos)")
    args = ap.parse_args()

    n = dup = 0
    seen = set()
    for path in args.files:
        try:
            items = list(photos_from(path))
        except (OSError, ValueError) as e:
            print(f"{path}: {e}", file=sys.stderr)
            continue
        if items:
            os.makedirs(args.output, exist_ok=True)
        for ext, img, title, when, model in items:
            digest = zlib.crc32(img)
            if digest in seen:          # identical photo already written
                dup += 1
                continue
            seen.add(digest)
            n += 1
            label = "WQV1" if model == 1 else f"WQV{model}"
            stem = f"{label}_{when:%Y%m%d_%H%M}" if when else f"{label}_nodate"
            fn = f"{stem}_{n:03d}" + (f" {safe(title)}" if safe(title) else "") + "." + ext
            path_out = os.path.join(args.output, fn)
            with open(path_out, "wb") as f:
                f.write(img)
            if when:
                t = when.timestamp()
                os.utime(path_out, (t, t))
    if n or dup:
        print(f"{n} photo(s) written to {args.output}" + (f", {dup} identical duplicate(s) skipped" if dup else ""))


if __name__ == "__main__":
    main()
