# Other people's parts

Quake II for the Sensus as a whole is under the GNU General Public License, version 2 or later ([licence](quake2.txt)), because of its engine. Its whole source:
https://github.com/AYastrebov/sensus-quake2, at the tag of the version. **No game data is in it.** Quake II is a trademark of id Software; this app is not made or approved by id Software, ZeniMax or Volvo.

**Yamagi Quake II**, the engine, its OpenGL ES 3 renderer and the game code: https://github.com/yquake2/yquake2, commit `a23d414e` (`third_party/yquake2/ORIGIN.txt`),
Copyright (C) 1997-2001 Id Software, Inc., and its later authors, GPL-2.0-or-later. Changed here on 2026-12-31: `patches/` has each change. In it:

- `stb_image`, `stb_image_resize`, `stb_image_write`, `stb_vorbis` by Sean Barrett and others: MIT, Copyright (c) 2017 Sean Barrett, or public domain.
- `miniz`: MIT, Copyright 2013-2014 RAD Game Tools and Valve Software, 2010-2014 Rich Geldreich and Tenacious Software LLC.
- MiniZip's `unzip` and `ioapi`: Copyright (C) 1998-2026 Gilles Vollant, 2007-2008 Even Rouault, 2009-2010 Mathias Svensson, on the terms of zlib, which its headers have.
- The OpenGL loader made by glad, with `khrplatform.h`: Copyright (c) 2008-2018 The Khronos Group Inc., MIT.
- `HandmadeMath`, `rand.c` (KISS), `md4.c`: public domain. `DG_dynarr`: its header has its terms.

**musl**, single files of the C library: https://musl.libc.org, commit `35ae119d`, MIT, Copyright (c) 2005-2020 Rich Felker, et al.; `third_party/musl/COPYRIGHT` has the list of authors and the terms of the parts by Sun Microsystems and Arm.

**The view program, log and drawing**, from https://github.com/AYastrebov/sensus-kit (`host/`, pinned in `kit/`), and `host/ihupad.*` from https://github.com/AYastrebov/sensus-gamepad: MIT, Copyright (c) 2026 AYastrebov.
**The start-up code and system library**, from the [OpenIHU SDK](https://github.com/x119/OpenIHU): MIT, Copyright (c) 2026 X119 and OpenIHU contributors.

The MIT licence, for all the parts above that name it:

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
