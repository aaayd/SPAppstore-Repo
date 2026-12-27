#!/usr/bin/env python3
"""Do two apps of this repository get in each other's way on a unit, and do their icons fit its menu?

  python tools/check-conflicts.py                                         this folder
  python tools/check-conflicts.py --also origin/main --also origin/beta   and against what those branches have
  python tools/check-conflicts.py --repo-tool path/to/repo-tool.py        looks into .vbf packages too

People install apps from both branches, so an app must not collide with one on the other branch either.

A conflict between two apps that are both on those branches already, and that is there too, is only a warning: a new app is not
held up by an old problem of others.

Errors, which make it fail:
  id          two apps with one PackageID, or a PackageID that now belongs to somebody else's app
  name        two apps with one name
  program     two apps with a program of the same name
  folder      an app that names the folder of another one, or two that use the same place on the unit
  port        two apps that use the same port on 127.0.0.1
  object      two apps with the same shared memory, mutex or event
  firewall    two apps with the same firewall sublayer: closing the one can take the rules of the other
  icon        an icon for the unit's menu that is not square, or whose picture comes too near to the edge: the unit scales the whole
              canvas, so a picture without room around it sticks out among the others. An app that is on those branches in
              this very version only gets a warning
Warnings:
  part        two apps with one PartNumber. What the unit makes of that is not known
  library     two apps with different DLLs of the same name

It reads the packages and never runs them. So it sees names and paths that are written out in a program, a script or the
manifest, and not those that are put together while the app runs. No conflict found does not prove that there is none.

Needs only Python 3.8 or later. No package is unpacked to the disk."""
import argparse
import hashlib
import importlib.util
import io
import json
import os
import re
import struct
import subprocess
import sys
import uuid
import zipfile
import zlib
from collections import defaultdict

UNPACKED_MAX = 512 << 20
# Homebrew is on every unit that has these apps: https://github.com/aaayd/SPAppstore
HOMEBREW = {"id": 0xC1, "name": "Homebrew", "ports": {47110}, "places": {r"\hdd3\homebrew\logs\homebrew"}}
# What more than one app may have, and why. Add to it only what belongs to the unit or is meant to be shared.
ALLOWED = {
    ("object", "ui_funcdb_sharedinfo_memory"): "the unit's own shared memory, which apps only read",
    ("object", "dipoqueueevent"): "of the unit's CarPlay (DipoClient.dll): who shows the picture has to open it",
    ("object", "dipoqueuelock"): "the same",
}
OBJECT_CALLS = (b"CreateMutexW", b"CreateFileMappingW", b"CreateEventW", b"CreateSemaphoreW")
OBJECT_NAME = re.compile(r"(?=.{6,80}$)(?!(?-i:gl|egl|Co)(?-i:[A-Z]))[A-Za-z][A-Za-z0-9]*(?:[_.\-][A-Za-z0-9]+)*(?:Permit|Link|Mutex|Event|Map|Mapping|Memory|Shared|Block|Board|Service|Lock|Semaphore|Instance)[A-Za-z0-9_]{0,8}$", re.I)
APP_FOLDER = re.compile(r"\\Qt\\0x([0-9A-Fa-f]{1,8})(?![0-9A-Fa-f])", re.I)
PORT = re.compile(r"(?:127\.0\.0\.1|localhost):(\d{2,5})(?!\d)", re.I)
# Places that all apps share: only what lies below them belongs to one app. The unit's own (\Windows) are only read.
SHARED = {r"\temp", r"\hdd3", r"\hdd3\qt", r"\hdd3\homebrew", r"\hdd3\homebrew\logs"}
PLACE = re.compile(r"\\(?:Temp|HDD\d+|SD\d*|Flash)(?:\\[^\\/:*?\"<>|\r\n]+)+", re.I)
# GUIDs in programs that are not a sublayer of the app's own: those of Windows (fwpmu.h), and the unit's video decoder and renderer
FW_CONNECT_V4 = uuid.UUID("c38d57d1-05a7-4c33-904f-7fbceee60e82").bytes_le         # FWPM_LAYER_ALE_AUTH_CONNECT_V4: rules for apps name it
NOT_A_SUBLAYER = {FW_CONNECT_V4} | {uuid.UUID(g).bytes_le for g in (
    "d78e1e87-8644-4ea5-9437-d809ecefc971",      # FWPM_CONDITION_ALE_APP_ID
    "632ce23b-5167-435c-86d7-e903684aa80c",      # FWPM_CONDITION_FLAGS
    "d9ee00de-c1ef-4617-bfe3-ffd8f5a08957",      # FWPM_CONDITION_IP_LOCAL_ADDRESS
    "0c1ba1af-5765-453f-af22-a8f791ac775b",      # FWPM_CONDITION_IP_LOCAL_PORT
    "3971ef2b-623e-4f9a-8cb1-6e79b806b9a7",      # FWPM_CONDITION_IP_PROTOCOL
    "b235ae9a-1d64-49b8-a44c-5ff3d9095045",      # FWPM_CONDITION_IP_REMOTE_ADDRESS
    "c35a604d-d22b-4e1a-91b4-68f674ee674b",      # FWPM_CONDITION_IP_REMOTE_PORT
    "4a72393b-319f-44bc-84c3-ba54dcb3b6b4",      # FWPM_LAYER_ALE_AUTH_CONNECT_V6
    "88bb5dad-76d7-4227-9c71-df0a3ed7be7e",      # FWPM_LAYER_ALE_AUTH_LISTEN_V4
    "7ac9de24-17dd-4814-b4bd-a9fbc95a321b",      # FWPM_LAYER_ALE_AUTH_LISTEN_V6
    "e1cd9fe7-f4b5-4273-96c0-592e487b8650",      # FWPM_LAYER_ALE_AUTH_RECV_ACCEPT_V4
    "a3b42c97-9f04-4672-b87e-cee9c483257f",      # FWPM_LAYER_ALE_AUTH_RECV_ACCEPT_V6
    "eebecc03-ced4-4380-819a-2734397b2b74",      # FWPM_SUBLAYER_UNIVERSAL
    "c0d6622f-b27a-4f4b-adba-11167fffcbcb",      # decoder
    "ff979ef3-921d-41b6-b08b-46b1bb98c37c",      # renderer
)}
# The icons that a manifest names for the unit's menu, and how much of the canvas has to stay clear on every side
ICONS = ("IconPath", "IconPathOTA", "IconPathMinimized", "AppIcon")
ICON_ROOM = 0.08
ICON_SIDE_MAX = 2048
FAINT = 16                                                # alpha up to this (of 255) is not seen: soft edges and shadows


class Bad(Exception):
    pass


class App:
    def __init__(self, where, entry):
        self.where, self.entry = where, entry
        self.id, self.name = number(entry.get("id")), str(entry.get("name", ""))
        self.author, self.version = str(entry.get("author", "")), str(entry.get("version", ""))
        self.part, self.has = "", defaultdict(set)        # what it uses: kind -> values
        self.libraries, self.icons = {}, []

    def __str__(self):
        return "%s %s (0x%08X%s)" % (self.name, self.version, self.id, ", on " + self.where if self.where else "")


def number(v):
    try:
        return int(str(v), 16 if str(v).lower().startswith("0x") else 10)
    except ValueError:
        return 0


def text_of(data):
    return data.decode("utf-16", "replace") if data[:2] in (b"\xff\xfe", b"\xfe\xff") else data.decode("utf-8", "replace")


def strings(data):
    """the texts in a program: (plain ones, wide ones)"""
    plain = {m.group().decode("ascii") for m in re.finditer(rb"[\x20-\x7e]{4,}", data)}
    wide = {m.group().decode("utf-16-le") for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)}
    return plain, wide


def sublayers(data):
    """GUIDs of the app's own that lie next to the firewall layer's: made at random, so equal ones are copies"""
    out, at = set(), data.find(FW_CONNECT_V4)
    while at >= 0:
        for o in range(max(at % 4, at - 256), min(len(data) - 16, at + 272), 4):
            g = data[o:o + 16]
            if g[7] >> 4 == 4 and g[8] >> 6 == 2 and g not in NOT_A_SUBLAYER and b"\0\0\0\0" not in g and len(set(g)) > 9:
                out.add(g)
        at = data.find(FW_CONNECT_V4, at + 1)
    # one read a few bytes too early or too late can look like a GUID as well; it overlaps a known one
    known = [i for g in NOT_A_SUBLAYER for i in [data.find(g)] if i >= 0]
    return {"%08x-%04x-%04x-%s-%s" % (struct.unpack("<IHH", g[:8]) + (g[8:10].hex(), g[10:].hex()))
            for g in out if not any(abs(data.find(g) - k) < 16 for k in known)}


def place(path):
    """the part of a path that is one app's own, or None: "\\HDD3\\homebrew\\Weather\\a.txt" -> "\\hdd3\\homebrew\\weather" """
    parts = path.lower().rstrip("\\ .").split("\\")[1:]
    for n in range(1, len(parts) + 1):
        if "\\" + "\\".join(parts[:n]) not in SHARED:
            break
    else:
        return None
    own = parts[n - 1]
    if n == 1 or re.fullmatch(r"(?:%[-0-9.]*[a-z]+|\W)*", own) or parts[:n - 1][-1:] == ["qt"]:
        return None                                       # a drive, a name filled in at run time, or an app folder (looked at by itself)
    return "\\" + "\\".join(parts[:n])


def png_alpha(data):
    """(width, height, the rows of a PNG as lists of alpha 0-255)"""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise Bad("is not a PNG")
    at, packed, clear, head = 8, b"", None, None
    while at + 8 <= len(data):
        size, kind = struct.unpack_from(">I4s", data, at)
        body = data[at + 8:at + 8 + size]
        if kind == b"IHDR" and size == 13:
            head = struct.unpack(">IIBBBBB", body)
        elif kind == b"tRNS":
            clear = body
        elif kind == b"IDAT":
            packed += body
        at += 12 + size
    if not head:
        raise Bad("is a broken PNG")
    w, h, depth, color, _, _, interlaced = head
    if not (0 < w <= ICON_SIDE_MAX and 0 < h <= ICON_SIDE_MAX):
        raise Bad("is %d x %d: more than %d is not looked at" % (w, h, ICON_SIDE_MAX))
    if color in (0, 2, 3) and clear is None:
        return w, h, [[255] * w] * h                      # nothing in it is transparent
    if interlaced or color not in (3, 4, 6) or depth not in ((1, 2, 4, 8) if color == 3 else (8, 16)):
        raise Bad("is a kind of PNG that cannot be measured here: save it as plain RGBA")
    bits = depth * {3: 1, 4: 2, 6: 4}[color]
    line, step = (w * bits + 7) // 8, max(1, bits // 8)
    try:
        raw = zlib.decompressobj().decompress(packed, (line + 1) * h)
    except zlib.error:
        raise Bad("is a broken PNG")
    if len(raw) != (line + 1) * h:
        raise Bad("is a broken PNG")
    rows, above = [], bytearray(line)
    for y in range(h):
        how, row = raw[y * (line + 1)], bytearray(raw[y * (line + 1) + 1:(y + 1) * (line + 1)])
        if how > 4:
            raise Bad("is a broken PNG")
        for i in range(line if how else 0):
            a, b, c = row[i - step] if i >= step else 0, above[i], above[i - step] if i >= step else 0
            if how == 4:
                pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
                a = a if pa <= pb and pa <= pc else b if pb <= pc else c
            row[i] = (row[i] + (a, b, (a + b) >> 1, a)[how - 1]) & 255
        above = row
        if color == 3:
            mask = (1 << depth) - 1
            numbers = (row[x * depth // 8] >> (8 - depth - x * depth % 8) & mask for x in range(w))
            rows.append([clear[n] if n < len(clear) else 255 for n in numbers])
        else:
            rows.append(list(row[step - depth // 8::step]))
    return w, h, rows


def icon_problem(data):
    """what is wrong with an icon for the unit's menu, or None"""
    w, h, rows = png_alpha(data)
    if w != h:
        return "is %d x %d: it has to be square" % (w, h)
    seen = [[x for x in range(w) if row[x] > FAINT] for row in rows]
    lines = [y for y in range(h) if seen[y]]
    if not lines:
        return "is empty"
    room = min(min(s[0] for s in seen if s), w - 1 - max(s[-1] for s in seen if s), lines[0], h - 1 - lines[-1])
    if room < ICON_ROOM * w:
        return "overflows: its picture leaves %d of %d pixels clear at the edge, and needs %d or more on every side" % (room, w, -int(-ICON_ROOM * w // 1))
    return None


def look_into(app, files):
    manifest = next((d for n, d in files.items() if n.lower() == "manifestfile.ini"), None)
    if manifest is None:
        raise Bad("has no ManifestFile.ini")
    get = lambda key: (re.search(r'^[ \t]*%s[ \t]*=[ \t]*"?([^"\r\n;]*)' % key, text_of(manifest), re.M | re.I) or [None, ""])[1].strip()
    if number(get("PackageID")) != app.id:
        raise Bad("has the PackageID %s in its manifest, but 0x%08X in the index" % (get("PackageID"), app.id))
    app.part = get("PartNumber")
    lower = {n.lower(): n for n in files}
    for icon in sorted({get(k).replace("\\", "/").lower() for k in ICONS} & set(lower)):
        try:
            wrong, level = icon_problem(files[lower[icon]]), "error"
        except Bad as e:
            wrong, level = str(e), "warning"
        if wrong:
            app.icons.append((level, "%s %s" % (lower[icon], wrong)))
    for name, data in files.items():
        base, ext = name.rsplit("/", 1)[-1].lower(), name.lower().rsplit(".", 1)[-1]
        if ext in ("exe", "dll"):
            plain, wide = strings(data)
            if ext == "exe":
                app.has["program"].add(base)
            else:
                app.libraries[base] = hashlib.sha256(data).hexdigest()
            if any(c in data for c in OBJECT_CALLS):
                app.has["object"] |= {t for t in wide if OBJECT_NAME.match(t)}
            app.has["firewall"] |= sublayers(data)
            texts = plain | wide
        elif ext in ("qml", "js", "ini", "json", "conf", "txt") and base not in ("license.txt", "notice.txt"):
            texts = {text_of(data).replace("\\\\", "\\")}
        else:
            continue
        for t in texts:
            app.has["port"] |= {int(p) for p in PORT.findall(t) if 0 < int(p) < 65536}
            app.has["other"] |= {int(i, 16) for i in APP_FOLDER.findall(t) if int(i, 16) != app.id}
            app.has["folder"] |= {p for p in map(place, PLACE.findall(t)) if p}


def unpack(data, tool):
    if not zipfile.is_zipfile(io.BytesIO(data)):
        if not data[:64].lstrip().startswith(b"vbf_version"):
            raise Bad("is neither a zip nor a VBF")
        if not tool:
            return None
        try:
            return tool.vbf_files(data)
        except tool.Bad as e:
            raise Bad(str(e))
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        if sum(i.file_size for i in z.infolist()) > UNPACKED_MAX:
            raise Bad("unpacks to more than %d MB" % (UNPACKED_MAX >> 20))
        return {i.filename.replace("\\", "/"): z.read(i) for i in z.infolist() if not i.is_dir()}


def read_apps(where, read, tool, say):
    """the newest version of every app there: older ones are never on a unit together with others' newest by default"""
    apps = []
    for entry in json.loads(read("spappstore.json").decode("utf-8-sig")).get("apps", []):
        app = App(where, entry)
        apps.append(app)
        url = str(entry.get("url", ""))
        if "://" in url:
            say("notice", "%s is hosted elsewhere: only its ID and its name are compared" % app)
            continue
        try:
            if url.startswith("/") or ".." in url.replace("\\", "/").split("/"):
                raise Bad("has an address outside this repository")
            files = unpack(read(url), tool)
            if files is None:
                say("notice", "%s is a VBF: only its ID and its name are compared (--repo-tool looks into it)" % app)
            else:
                look_into(app, files)
        except (Bad, OSError, subprocess.CalledProcessError, zipfile.BadZipFile, RuntimeError, NotImplementedError, EOFError) as e:
            say("notice" if where else "error", "%s cannot be read: %s" % (app, e))
    return apps


def conflicts(a, b):
    """what two apps with different IDs have in common: (level, kind, value, words)"""
    if a.name.strip().lower() == b.name.strip().lower():
        yield "error", "name", "", "have the same name"
    for kind, words in (("program", "both have a program named %s"), ("port", "both use port %s on 127.0.0.1"), ("folder", "both use %s"),
                        ("object", "both have a shared object named %s"), ("firewall", "both use the firewall sublayer %s. Every app needs one of its own, with a new GUID")):
        ours, theirs = ({str(v).lower(): v for v in x.has[kind]} for x in (a, b))
        for v in sorted(set(ours) & set(theirs)):
            if (kind, v) not in ALLOWED:
                yield "error", kind, v, words % ours[v]
    for x, y in ((a, b), (b, a)):
        if y.id in x.has["other"]:
            yield "error", "folder", "of 0x%08X" % y.id, "are two apps, but %s names the folder of %s" % (x.name, y.name)
    if a.part and a.part == b.part:
        yield "warning", "part", a.part, "both have the PartNumber %s" % a.part
    for v in sorted(set(a.libraries) & set(b.libraries)):
        if a.libraries[v] != b.libraries[v]:
            yield "warning", "library", v, "have different files named %s" % v


def compare(here, there, say):
    """here: the apps of this folder; there: those of other branches"""
    pair = lambda a, b: frozenset((a.id, b.id))
    old = {(pair(a, b), kind, v) for n, a in enumerate(there) for b in there[n + 1:] if a.id != b.id for _, kind, v, _ in conflicts(a, b)}
    told = set()
    for n, a in enumerate(here):
        if a.id == HOMEBREW["id"] or a.name.strip().lower() == HOMEBREW["name"].lower():
            say("error", "id: %s takes the ID or the name of Homebrew itself" % a)
        for p in sorted(a.has["port"] & HOMEBREW["ports"]):
            say("error", "port: %s uses port %d, which is Homebrew's" % (a, p))
        for p in sorted(a.has["folder"] & HOMEBREW["places"]):
            say("error", "folder: %s uses %s, which is Homebrew's" % (a, p))
        for level, text in a.icons:
            known = level == "error" and any((level, text) in b.icons and (b.id, b.version) == (a.id, a.version) for b in there)
            say("warning" if known else level, "icon: %s of %s%s" % (text.split(" ", 1)[0], a, ": it " + text.split(" ", 1)[1] + (" (published already)" if known else "")))
        for b in here[n + 1:] + there:
            if a.id == b.id:
                if not b.where:
                    say("error", "id: %s and %s have the same PackageID" % (a, b))
                elif a.name.strip().lower() != b.name.strip().lower() and a.author.lower() != b.author.lower() and (a.id, b.name) not in told:
                    told.add((a.id, b.name))
                    say("error", "id: %s has the PackageID of %s, by somebody else. Pick a number that no other app uses" % (a, b))
                continue                                  # the same app
            for level, kind, v, words in conflicts(a, b):
                key = (pair(a, b), kind, v)
                if key not in told:
                    told.add(key)
                    known = level == "error" and key in old
                    say("warning" if known else level, "%s: %s and %s %s%s" % (kind, a, b, words, " (published already)" if known else ""))


def load_tool(path):
    spec = importlib.util.spec_from_file_location("repo_tool", path)
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    return tool


def main(argv=None):
    o = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    o.add_argument("repo", nargs="?", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    o.add_argument("--also", action="append", default=[], metavar="REF", help="compare with this branch as well")
    o.add_argument("--repo-tool", metavar="FILE", help="repo-tool.py, to look into .vbf packages")
    o.add_argument("--verbose", action="store_true", help="show what was found in each app")
    o = o.parse_args(argv)
    count = defaultdict(int)

    def say(level, text):
        count[level] += 1
        text = "".join(c if c.isprintable() else "?" for c in text)      # names come from packages: nothing in them may look like a command to GitHub
        if os.environ.get("GITHUB_ACTIONS") == "true":
            print("::%s::%s" % (level, text.replace("%", "%25")))
        else:
            print("%-8s %s" % (level.upper(), text))

    def from_disk(path):
        with open(os.path.join(o.repo, *path.split("/")), "rb") as f:
            return f.read()
    tool = load_tool(o.repo_tool) if o.repo_tool else None
    here, there = read_apps("", from_disk, tool, say), []
    for ref in o.also:
        read = lambda path, ref=ref: subprocess.run(["git", "-C", o.repo, "show", "%s:%s" % (ref, path)], check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout
        try:
            there += read_apps(ref, read, tool, lambda level, text: None)
        except subprocess.CalledProcessError:
            say("error", "there is no %s here to compare with" % ref)
    if o.verbose:
        for a in here:
            print(a, a.part, {k: sorted(v) for k, v in a.has.items() if v}, sorted(a.libraries))
    compare(here, there, say)
    print("%d apps here, %d on other branches: %d problem(s), %d warning(s)" % (len(here), len(there), count["error"], count["warning"]))
    return 1 if count["error"] else 0


if __name__ == "__main__":
    sys.exit(main())
