# Sauna Cedar — light themes for JetBrains IDEs and Vim

A warm light palette in cedar and pale wood tones, with dark ink text and one ember accent.
Every code color passes WCAG AA contrast (at least 4.5:1) on the editor background, the caret row
and the selection. The full table is in [CONTRAST.md](CONTRAST.md).

The same palette is also available as a [Thunderbird theme](https://github.com/divelux/thunderbird-sauna-cedar).

![Sauna Cedar in IntelliJ IDEA](screenshots/jetbrains-sauna-cedar-1280x800.png)

![Sauna Cedar in Vim (exported with :TOhtml)](screenshots/vim-sauna-cedar-1280x800.png)

## JetBrains IDEs (IntelliJ IDEA, PyCharm, WebStorm, and others, 2023.3+)

- From JetBrains Marketplace: Settings | Plugins | Marketplace, search for "Sauna Cedar".
- From a file: download `jetbrains/dist/sauna-cedar-1.0.0.jar`, then Settings | Plugins | gear icon |
  Install Plugin from Disk.

Then pick it in Settings | Appearance & Behavior | Appearance | Theme. The editor color scheme
comes with the theme. To use only the editor colors with another theme, import
`jetbrains/SaunaCedar.icls` in Settings | Editor | Color Scheme | gear icon | Import Scheme.

## Vim and Neovim

Copy `vim/colors/sauna_cedar.vim` to `~/.vim/colors/` (Neovim: `~/.config/nvim/colors/`), or use a
plugin manager with this repository, for example `Plug 'divelux/sauna-cedar-themes', { 'rtp': 'vim' }`.

```vim
set termguicolors      " exact palette in terminals with true color
colorscheme sauna_cedar
```

Without `termguicolors` the scheme falls back to tested xterm-256 colors (also 4.5:1 or better).
It sets `background=light`, covers the standard syntax and UI groups, diagnostics, diff, spell,
and the `:terminal` palette.

## Palette

| Role | Color |
| --- | --- |
| Editor background (pale wood) | `#f6ead8` |
| Window chrome (cedar) | `#e6cfae` |
| Text (ink) | `#2b1d12` |
| Accent (ember, focus and active tab only) | `#f0762e` |
| Keywords | `#9a3a10` |
| Strings | `#3a5c1d` |
| Numbers, constants | `#8a2f5c` |
| Functions, links | `#1d5470` |
| Types | `#7a4a0c` |
| Comments (italic) | `#65503b` |

## Build

Everything is generated from one palette file:

```sh
python3 tools/palette.py   # contrast check, fails below 4.5:1
python3 tools/build.py     # writes the JetBrains plugin (jar), the .icls, the Vim scheme, CONTRAST.md
```

The plugin jar is checked with the IntelliJ Plugin Verifier (result in `jetbrains/VERIFY.txt`).

## License

MIT, see [LICENSE](LICENSE).

Made by DIVELUX, a small family brand in Irvine, California.
More free sauna tools and printables: https://diveluxsaunahat.com/pages/sauna-tools
