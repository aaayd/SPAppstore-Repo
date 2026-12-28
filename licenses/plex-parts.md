# Whose work this is

This app is under the GNU General Public License 3.0 (`LICENSE`), because parts of it come from Android Auto+, which is. Its source is next to the package, in the `sources` folder of the repository it came from. These parts keep their own licences:

| Part | By | Licence |
|---|---|---|
| Films, series and music (fetched while running, not in the package) | your own Plex Media Server and plex.tv. This app is not made or endorsed by Plex; Plex is a trademark of Plex, Inc. | its terms of service |
| the app's icon (`assets/`, `tools/plex-icon.png`) | Plex, Inc., by way of [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Plex_favicon.png); its trademark, used to say which service this unofficial app is for | not under the GPL; the trademark is Plex's |
| `third_party/ffmpeg/` | the H.264 decoder of [FFmpeg](https://ffmpeg.org) 7.1.6, unmodified files; built into the program with the small stand-ins in `h264/` | LGPL 2.1 or later, `licenses/ffmpeg-lgpl-2.1.txt` |
| `core/media/aac_tables.h` | the tables of [FFmpeg](https://ffmpeg.org)'s AAC decoder | LGPL 2.1 or later, `licenses/ffmpeg-lgpl-2.1.txt` |
| `third_party/stb/` | [stb_image](https://github.com/nothings/stb) by Sean Barrett | MIT or public domain, `licenses/stb.txt` |
| `third_party/bearssl/` | [BearSSL](https://www.bearssl.org/) by Thomas Pornin | MIT, `licenses/bearssl.txt` |
| `third_party/qrcodegen/` | [QR Code generator](https://www.nayuki.io/page/qr-code-generator-library) by Project Nayuki | MIT, `licenses/qrcodegen.txt` |
| `qml/icons/` | Google's [Material Icons](https://github.com/google/material-design-icons) | Apache 2.0, `licenses/material-icons.txt` |
| `content/cacert.pem` | Mozilla's list of certificate roots, as [certifi](https://github.com/certifi/python-certifi) has it | [MPL 2.0](https://www.mozilla.org/MPL/2.0/) |
| `ihu/openihu/` | [OpenIHU](https://github.com/x119/OpenIHU) (X119) | MIT, `licenses/openihu.txt` |
| sound, decoder, drawing and driver display code in `view/` | [Android Auto+](https://github.com/aaayd/SensusAndroidAutoPlus) and its contributors | GPL 3.0 |
| start-up, HMI, network and toolchain code in `view/`, `core/` and `ihu/` | [Homebrew / SPAppstore](https://github.com/aaayd/SPAppstore), given under the GPL here by its author; the HMI sequence follows sls13n's [sensus-sdk](https://github.com/sls13n/sensus-sdk) | GPL 3.0 |
