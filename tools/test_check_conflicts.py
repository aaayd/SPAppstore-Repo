"""python -m unittest discover tools        makes small repositories with every kind of conflict and looks whether it is found"""
import contextlib
import importlib.util
import io
import json
import os
import struct
import subprocess
import tempfile
import unittest
import unittest.mock
import zipfile
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("check_conflicts", os.path.join(HERE, "check-conflicts.py"))
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)

SUBLAYER = bytes.fromhex("460c0b5de193584ab72141415052 4fda".replace(" ", ""))


def app(ident, name, part=None, **k):
    return dict(k, id=ident, name=name, part=part or "%08dAA" % ident, author=k.get("author", name))


def exe(*wide, plain=(), sublayer=None):
    out = b"MZ\0\0" + b"CreateMutexW\0\0\0\0"
    for t in wide:
        out += t.encode("utf-16-le") + b"\0\0"
    for t in plain:
        out += t.encode() + b"\0"
    out += b"\0" * (-len(out) % 4)
    return out + (cc.FW_CONNECT_V4 + b"\1\2\3\0" + sublayer if sublayer else b"") + b"\0" * 32


def png(size=84, room=14, high=None, color=6, filters=(0,), depth=8, interlaced=0):
    """a square with this much room around it"""
    high, rows, before = high or size, b"", None
    for y in range(high):
        on = [room <= x < size - room and room <= y < high - room for x in range(size)]
        if color == 6:
            row = b"".join((b"\x20\x90\x40\xff" if o else b"\xff\xff\xff\x05") for o in on)
            step = 4
        elif color == 3:
            text = "".join(format(1 if o else 0, "0%db" % depth) for o in on)
            row, step = bytes(int(text[i:i + 8].ljust(8, "0"), 2) for i in range(0, len(text), 8)), 1
        else:
            row, step = bytes(3 * size), 3
        above, how = before or bytes(len(row)), filters[y % len(filters)]
        out = bytearray()
        for i, v in enumerate(row):
            a, b, c = row[i - step] if i >= step else 0, above[i], above[i - step] if i >= step else 0
            p = a + b - c
            paeth = min((abs(p - a), 0, a), (abs(p - b), 1, b), (abs(p - c), 2, c))[2]
            out.append((v - (0, a, b, (a + b) // 2, paeth)[how]) & 255)
        rows, before = rows + bytes([how]) + out, row
    chunk = lambda k, d: struct.pack(">I", len(d)) + k + d + struct.pack(">I", zlib.crc32(k + d))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", size, high, depth, color, 0, 0, interlaced))
            + (chunk(b"PLTE", bytes(6)) + chunk(b"tRNS", b"\0\xff") if color == 3 else b"") + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))


class Conflicts(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.dir = t.name
        self.git("init", "-q", "-b", "work")
        # on GitHub the checker words its messages for GitHub; the tests read the plain ones
        env = unittest.mock.patch.dict(os.environ)
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop("GITHUB_ACTIONS", None)

    def git(self, *a):
        subprocess.run(["git", "-C", self.dir, "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false"] + list(a), check=True, stdout=subprocess.DEVNULL)

    def write(self, *apps):
        entries = []
        for a in apps:
            files = {"%s.exe" % a["name"].replace(" ", ""): a.get("exe", exe())}
            files.update(a.get("files", {}))
            text = "[Common]\r\nPackageID = 0x%08X\r\nPartNumber = \"%s\"\r\nIconPath = \"pane.png\"\r\nAppIcon = \"Tile.png\"\r\n" % (a.get("manifest", a["id"]), a["part"])
            url = "packages/0x%08X.zip" % a["id"] if "url" not in a else a["url"]
            if "url" not in a:
                os.makedirs(os.path.join(self.dir, "packages"), exist_ok=True)
                with zipfile.ZipFile(os.path.join(self.dir, url), "w") as z:
                    z.writestr("ManifestFile.ini", text.encode("utf-16"))
                    for n, d in files.items():
                        z.writestr(n, d)
            entries.append({"id": "0x%08X" % a["id"], "name": a["name"], "version": "1.0.0", "author": a["author"], "url": url})
        with open(os.path.join(self.dir, "spappstore.json"), "w") as f:
            json.dump({"format": 1, "name": "t", "apps": entries}, f)

    def branch(self, name, *apps):
        self.write(*apps)
        self.git("add", "-A")
        self.git("commit", "-qm", name)
        self.git("branch", "-f", name)

    def run_it(self, *apps, also=()):
        self.write(*apps)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cc.main([self.dir] + [x for r in also for x in ("--also", r)])
        return code, out.getvalue()

    def finds(self, word, *apps, **k):
        code, out = self.run_it(*apps, **k)
        self.assertEqual(code, 1, out)
        self.assertIn("ERROR    " + word, out)
        self.assertIn(" 1 problem(s)", out)
        return out

    def fine(self, *apps, warnings=0, **k):
        code, out = self.run_it(*apps, **k)
        self.assertEqual(code, 0, out)
        self.assertIn(" 0 problem(s), %d warning(s)" % warnings, out)
        return out

    def test_nothing(self):
        self.fine(app(0x50, "One"), app(0x51, "Two"))

    def test_same_id(self):
        code, out = self.run_it(app(0x50, "One"), app(0x50, "Two"))
        self.assertEqual(code, 1)
        self.assertIn("have the same PackageID", out)

    def test_same_name(self):
        code, out = self.run_it(app(0x50, "One"), app(0x51, "ONE"))
        self.assertEqual(code, 1)
        self.assertIn("have the same name", out)

    def test_id_taken_over(self):
        """repo-tool.py add puts an app with a used ID in place of the one that had it"""
        self.branch("main", app(0x50, "One"), app(0x51, "Two"))
        out = self.finds("id", app(0x50, "Other"), app(0x51, "Two"), also=["main"])
        self.assertIn("by somebody else", out)

    def test_id_used_on_the_other_branch(self):
        self.branch("beta", app(0x52, "Beta app"))
        self.branch("main", app(0x50, "One"))
        self.finds("id", app(0x50, "One"), app(0x52, "Mine"), also=["main", "beta"])

    def test_updates_and_new_names_are_fine(self):
        self.branch("main", app(0x50, "One", author="A"), app(0x51, "Two", author="B"))
        self.fine(app(0x50, "One more", author="A"), app(0x51, "Two", author="C"), also=["main"])

    def test_program(self):
        self.finds("program", app(0x50, "One", files={"Service.exe": exe()}), app(0x51, "Two", files={"bin/service.EXE": exe()}))

    def test_port(self):
        self.finds("port", app(0x50, "One", files={"qml/App.qml": 'base: "http://127.0.0.1:47200/api/"'}), app(0x51, "Two", exe=exe("http://localhost:47200/")))
        self.fine(app(0x50, "One", exe=exe("http://127.0.0.1:47200/")), app(0x51, "Two", exe=exe("http://127.0.0.1:47201/")))

    def test_shared_place(self):
        self.finds("folder", app(0x50, "One", exe=exe(r"\HDD3\homebrew\Stuff\a.txt")), app(0x51, "Two", exe=exe(plain=[r"\HDD3\homebrew\stuff\b.txt"])))
        self.finds("folder", app(0x50, "One", exe=exe(r"\Temp\picture.bmp")), app(0x51, "Two", exe=exe(r"\Temp\picture.bmp")))
        self.finds("folder", app(0x50, "One", exe=exe(r"\HDD3\homebrew\logs\App\view.log")), app(0x51, "Two", files={"a.js": r'var f = "\\HDD3\\homebrew\\logs\\App\\x.log"'}))

    def test_places_that_are_no_conflict(self):
        both = exe(r"\HDD3", r"\HDD3\homebrew", r"\HDD3\homebrew\logs\%s\%s", r"\Windows\GraphicsLib.dll", r"\Temp")
        self.fine(app(0x50, "One", exe=both), app(0x51, "Two", exe=both))
        self.fine(app(0x50, "One", exe=exe(r"\HDD3\homebrew\One\a")), app(0x51, "Two", exe=exe(r"\HDD3\homebrew\Two\a")))

    def test_folder_of_another_app(self):
        self.finds("folder", app(0x50, "One", exe=exe(r"\HDD3\Qt\0x00000051\data\key.txt")), app(0x51, "Two", exe=exe(r"\HDD3\Qt\0x00000051\app")))

    def test_shared_object(self):
        self.finds("object", app(0x50, "One", exe=exe("AppPermit")), app(0x51, "Two", exe=exe("AppPermit")))
        same = exe("UI_FUNCDB_SHAREDINFO_MEMORY", "DIPOQUEUELOCK", "glLinkProgram", "CoCreateInstance")
        self.fine(app(0x50, "One", exe=same), app(0x51, "Two", exe=same))

    def test_firewall(self):
        self.finds("firewall", app(0x50, "One", exe=exe(sublayer=SUBLAYER)), app(0x51, "Two", exe=exe("x" * 7, sublayer=SUBLAYER)))
        self.fine(app(0x50, "One", exe=exe(sublayer=SUBLAYER)), app(0x51, "Two", exe=exe(sublayer=SUBLAYER[:15] + b"\xdb")))

    def test_windows_own_guids_are_no_sublayer(self):
        for g in cc.NOT_A_SUBLAYER:
            self.fine(app(0x50, "One", exe=exe(sublayer=g)), app(0x51, "Two", exe=exe(sublayer=g)))

    def test_homebrew_itself(self):
        self.finds("id", app(0xC1, "One"))
        self.finds("port", app(0x50, "One", exe=exe("http://127.0.0.1:47110/")))
        self.finds("folder", app(0x50, "One", exe=exe(r"\HDD3\homebrew\logs\Homebrew\view.log")))

    def test_only_warnings(self):
        self.fine(app(0x50, "One", part="12345678AA"), app(0x51, "Two", part="12345678AA"), warnings=1)
        self.fine(app(0x50, "One", files={"a.dll": b"1"}), app(0x51, "Two", files={"A.dll": b"2"}), warnings=1)
        self.fine(app(0x50, "One", files={"a.dll": b"1"}), app(0x51, "Two", files={"a.dll": b"1"}))

    def test_an_old_conflict_holds_nobody_up(self):
        old = [app(0x50, "One", exe=exe("AppPermit")), app(0x51, "Two", exe=exe("AppPermit"))]
        self.branch("main", *old)
        self.assertIn("published already", self.fine(*old, app(0x52, "New"), also=["main"], warnings=1))
        code, out = self.run_it(*old, app(0x52, "New", exe=exe("AppPermit")), also=["main"])
        self.assertIn("2 problem(s), 1 warning(s)", out)

    def test_icons(self):
        one = lambda **files: app(0x50, "One", files={k + ".png": v for k, v in files.items()})
        self.fine(one(pane=png(), tile=png(176, 28)))
        for good in (png(color=3, depth=1), png(color=3, depth=4), png(color=3), png(filters=(0, 1, 2, 3, 4)), png(room=7)):
            self.fine(one(pane=good))
        for bad in (png(room=0), png(room=6), png(color=2), png(room=2, color=3, depth=2), png(room=0, filters=(4, 3, 2, 1))):
            self.assertIn("overflows", self.finds("icon: pane.png", one(pane=bad)))
        self.finds("icon: tile.png", one(pane=png(), tile=png(176, 3)))
        self.assertIn("square", self.finds("icon", one(pane=png(high=60))))
        self.assertIn("is empty", self.finds("icon", one(pane=png(room=42))))
        self.fine(one(other=png(room=0)))                 # not one that the manifest names
        for odd in (png(interlaced=1), png(size=3000, high=1), b"GIF89a", png()[:200]):
            self.fine(one(pane=odd), warnings=1)

    def test_an_old_icon_holds_up_only_its_own_update(self):
        old = app(0x50, "One", files={"pane.png": png(room=0)})
        self.branch("main", old)
        self.fine(old, app(0x51, "New"), also=["main"], warnings=1)
        self.write(old)
        index = os.path.join(self.dir, "spappstore.json")
        with open(index) as f:
            text = f.read().replace("1.0.0", "1.0.1")
        with open(index, "w") as f:
            f.write(text)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cc.main([self.dir, "--also", "main"]), 1)

    def test_packages_that_cannot_be_trusted(self):
        self.finds("One", app(0x50, "One", manifest=0x51))
        self.finds("One", app(0x50, "One", url="../secret.zip"))
        self.finds("One", app(0x50, "One", url="packages/missing.zip"))

    def test_names_cannot_give_commands_to_github(self):
        os.environ["GITHUB_ACTIONS"] = "true"
        _, out = self.run_it(app(0x50, "One"), app(0x51, "One\n::error::x"), app(0x50, "Two\r::stop-commands::x"))
        self.assertFalse([l for l in out.splitlines() if l.startswith(("::error::x", "::stop"))], out)

    def test_missing_branch(self):
        self.assertIn("there is no nowhere here", self.run_it(app(0x50, "One"), also=["nowhere"])[1])


if __name__ == "__main__":
    unittest.main()
