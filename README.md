<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="svg/wide-on-dark.svg">
    <img src="svg/wide-on-light.svg" alt="LedFx" height="160">
  </picture>
</p>

# LedFx's logo and artwork

This repository is the source of LedFx's logo. Everything in `svg/`, `files/` and
`preview/` comes from [`draw.py`](draw.py) with one command. The name is written
**LedFx**, never in capitals.

The logo is a white FX on a dark disc, with a rainbow around it: blue at the top, cyan
and green on the right, yellow at the bottom, red and magenta on the left. This is a clean
drawing of the logo LedFx has had since 2020: true circles, straight lines, and
sharp at every size.

## The variants

The names are those in `svg/`.

| Name | On light | On dark | For |
| --- | --- | --- | --- |
| `icon` | <img src="preview/icon-on-light.png" height="96"> | <img src="preview/icon-on-dark.png" height="96"> | The logo. Take this one unless a line below fits better. |
| `icon-bold` | <img src="preview/icon-bold-on-light.png" height="96"> | <img src="preview/icon-bold-on-dark.png" height="96"> | The logo for small places: browser tabs, the tray, 32 pixels or less. |
| `square` | <img src="preview/square-on-light.png" height="96"> | <img src="preview/square-on-dark.png" height="96"> | Phones and stores that cut out their own shape. |
| `maskable` | <img src="preview/maskable-on-light.png" height="96"> | <img src="preview/maskable-on-dark.png" height="96"> | Android: everything that matters lies in the safe zone, a circle of 80% of the width. |
| `ring` | <img src="preview/ring-on-light.png" height="96"> | <img src="preview/ring-on-dark.png" height="96"> | The rim alone. |
| `fx-white` | <img src="preview/fx-white-on-light.png" height="96"> | <img src="preview/fx-white-on-dark.png" height="96"> | The mark alone, for dark backgrounds. |
| `fx-black` | <img src="preview/fx-black-on-light.png" height="96"> | <img src="preview/fx-black-on-dark.png" height="96"> | The mark alone, for light backgrounds. |
| `wide-on-light` | <img src="preview/wide-on-light-on-light.png" height="96"> | <img src="preview/wide-on-light-on-dark.png" height="96"> | The logo with the name, for light backgrounds. |
| `wide-on-dark` | <img src="preview/wide-on-dark-on-light.png" height="96"> | <img src="preview/wide-on-dark-on-dark.png" height="96"> | The logo with the name, for dark backgrounds. |
| `banner` | <img src="preview/banner-on-light.png" height="96"> | <img src="preview/banner-on-dark.png" height="96"> | The same on a plate of its own, where only one picture is possible. |
| `social` | <img src="preview/social-on-light.png" height="96"> | <img src="preview/social-on-dark.png" height="96"> | The picture for a shared link. |
| `discord-banner` | <img src="preview/discord-banner-on-light.png" height="96"> | <img src="preview/discord-banner-on-dark.png" height="96"> | Behind the round logo, where the page adds that and the name itself. |
| `setup-side` | <img src="preview/setup-side-on-light.png" height="96"> | <img src="preview/setup-side-on-dark.png" height="96"> | Beside the first and the last page of LedFx's setup for Windows. |
| `setup-header` | <img src="preview/setup-header-on-light.png" height="96"> | <img src="preview/setup-header-on-dark.png" height="96"> | Beside the title of its other pages. |
| `uninstall` | <img src="preview/uninstall-on-light.png" height="96"> | <img src="preview/uninstall-on-dark.png" height="96"> | The Windows uninstaller. |

[`svg/animated.svg`](svg/animated.svg) is the animated logo: the rim turns while the FX is written.

<img src="svg/animated.svg" alt="The animated logo" height="160">

Leave free space round the logo, at least an eighth of its width on each side: no text, no
other logo, no edge of a page.

## Which file for what

| For | File |
| --- | --- |
| A page or a document | `svg/icon.svg`, or `files/icon/icon-*.png` from 16 to 2048 pixels |
| A README | `svg/wide-on-light.svg` and `svg/wide-on-dark.svg`, or `files/wide/banner.png` |
| Windows | `files/windows/ledfx.ico` (16, 20, 24, 32, 40, 48, 64, 128, 256), for LedFx and its setup; `uninstall.ico` |
| The pages of LedFx's setup for Windows | `files/windows/setup-side-*.png` (the first and the last page) and `setup-header-*.png` (the others), one for each scaling from 100 to 300 percent |
| Mac | `files/mac/ledfx.icns` (16 to 1024); `menubarTemplate.png` with `@2x` and `@3x` for the menu bar |
| A tray icon | `files/icon/tray-512.png` |
| A web page's icon | `files/web/favicon.ico` (16, 32, 48) and `files/web/favicon.svg` |
| iPhone and iPad | `files/web/apple-touch-icon.png` (180, no transparency) |
| Android and installed web pages | `files/web/icon-192.png`, `icon-512.png`, and `icon-maskable-512.png` with `"purpose": "maskable"` |
| A store | `files/square/square-512.png`, `square-1024.png` |
| A shared link, such as a repository's social preview | `files/wide/social-preview.png` (1280 by 640) |
| The banner of a profile on Discord | `files/wide/discord-banner.png` (1360 by 480). The round logo covers its lower left, so it has no logo or text of its own |
| A moving logo | `files/animated/animated.svg`; `animated-512.gif` and `animated-64.gif` where an SVG is not possible |

The icons of 16, 20, 24, 32, 40 and 48 pixels are drawings of their own
(`svg/small/`): a larger FX, a thinner rim, and lines that lie on whole pixels. Do not
make them by shrinking a larger one.

## Colors

| | |
| --- | --- |
| Disc, and the name on light | `#2c2f33` |
| FX, and the name on dark | `#ffffff` |
| Plate of the banner and the social preview | `#1b1d20` |

The rainbow, in the middle of the rim, clockwise from the top:

| 0° | 30° | 60° | 90° | 120° | 150° | 180° | 210° | 240° | 270° | 300° | 330° |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `#6d47ff` | `#477dff` | `#47d9ff` | `#47ffc9` | `#47ff6d` | `#7dff47` | `#d9ff47` | `#ffc947` | `#ff6d47` | `#ff477d` | `#ff47d9` | `#c947ff` |

It leans: from the rim's inner to its outer edge, the hue moves by 35°.

The amber of LedFx's web page is not a color of the logo.

## Building

With [uv](https://docs.astral.sh/uv/) alone:

```sh
uv run build.py          # makes everything again
uv run build.py --check  # changes nothing; fails when a committed file differs
uv run ruff check --fix  # lint
uv run ruff format       # format
```

CI runs the other checks (actionlint, zizmor, ...).

To run all of them yourself, install [mise](https://mise.jdx.dev). It provides uv and the
other tools, in the versions that CI uses:

```sh
mise install
mise run setup                   # installs the Python tools
mise run check                   # ruff, actionlint, zizmor, ..., then build.py --check
mise run fix                     # repairs what can be repaired; builds nothing
mise exec -- hk install --mise   # optional: git checks each commit, without the build
```

The checks run in [hk](https://hk.jdx.dev), which has no build for Intel Macs. There,
`check` and `fix` don't work: use the uv commands, and leave the other checks to CI. Most of
the checks come from [LedFx/.github](https://github.com/LedFx/.github#checks); `hk.pkl`
names its commit.

To change the logo, change `draw.py`, run the build, and commit what it wrote. An SVG that
was changed by hand is written over. CI runs the check on x86-64 Linux, where the files are
the same to the byte each time. On systems other than x86-64 Linux, `build.py --check` may
name files that you didn't change, and CI decides. The versions of the tools are locked: a
new one can change some bytes.

Pull requests reach `main` through the
[merge queue](https://github.com/LedFx/.github/blob/main/docs/merge-queue.md).

## Where the files go in LedFx/LedFx

After a change here, copy these.

| There | From here |
| --- | --- |
| `ledfx_assets/discord.png` | `files/icon/icon-512.png` |
| `ledfx_assets/tray.png` | `files/icon/tray-512.png` |
| `ledfx_assets/discord.ico` | `files/windows/ledfx.ico` |
| `ledfx_assets/favicon.ico` | `files/web/favicon.ico` |
| `ledfx_assets/logo.icns` | `files/mac/ledfx.icns` |
| `ledfx_assets/discord_square.png` | `files/square/square-512.png` |
| `ledfx_assets/banner.png` | `files/wide/banner.png` |
| `ledfx_assets/fx_white.png` | `files/mark/fx-white-512x512.png` |
| `ledfx_assets/fx_black.png` | `files/mark/fx-black-512x512.png` |
| `installer/icons/install_icon.ico` | `files/windows/ledfx.ico` |
| `installer/icons/install_icon.png` | `files/icon/icon-512.png` |

`banner.png` has to keep its name: LedFx's pages on PyPI load it from there.
`animated.gif` is what the GIF player effect shows at first, and stays as it is.

LedFx's new page (`ui/`) takes `svg/icon.svg` and the icons of `files/web/`.

## The original files

`original/` holds the artwork of LedFx/LedFx as it was at commit `502da7986`, unchanged and
in the same folders: the GIMP files `icon_source.xcf` and `banner.xcf`, the outline
`logo_path.svg`, the pictures of the animation, and everything made from them. They are
history, among them the old pastel banner. Do not use them for something new.

## Using the logo

You don't need to ask us if you want to show LedFx's logo:

- to write or talk about LedFx, or to link to it
- to say that your program or your device works with LedFx
- on the pages of LedFx's own projects, whatever license they have

You can use any size and file format. Please don't change anything else about it. Don't
use it as the logo of something else, and don't make it look as if LedFx made or supports
something that it didn't.

The files are under the GPL-3.0, like LedFx. This section takes away nothing that the
license allows.

## Who made it

Matthew Bowley ([Mattallmighty](https://github.com/Mattallmighty)) designed and drew the logo, the ring, the banner and the
animation. The first icons for iOS came from thatdonfc, the first Mac icon from
Yeon Vinzenz Varapragasam, and the first installer icons from PastaLaPate.

The letters of the name and of the line below it are outlines from [Geist](https://github.com/vercel/geist-font) Bold,
under the SIL Open Font License 1.1. No font is needed to show them.

## License

GPL-3.0, like LedFx: see [LICENSE](LICENSE).
