#!/usr/bin/env python3
"""Sauna Cedar palette (single source of truth) + WCAG 2.x contrast check.

Run: python3 tools/palette.py   (exit code 1 if any text pair is below 4.5:1)
"""
import sys

# --- surfaces (true colour) -------------------------------------------------
BG = "#f6ead8"         # editor background, pale wood
PAPER = "#fbf4e9"      # popups, lighter panels
FIELD = "#fffaf2"      # input fields, menus
CEDAR = "#e6cfae"      # window chrome, tab strip
GUTTER = "#f0e2cc"     # editor gutter
CURLINE = "#efdfc6"    # caret row
SELECTION = "#f5d7bb"  # selection / selected rows (ember tint)
SEARCH = "#f2d58c"     # search match background
BORDER = "#d9bf9b"
BORDER_DARK = "#b8936a"
EMBER = "#f0762e"      # accent: focus rings, active tab line (never text)
EMBER_DARK = "#9a3a10" # accent used under white text (default button)
CARET = "#c2541a"      # caret (non-text, needs 3:1)

# --- text tokens: name -> (true colour, xterm-256 index for the vim fallback)
TOKENS = {
    "text":       ("#2b1d12", 52),
    "comment":    ("#65503b", 240),
    "keyword":    ("#9a3a10", 88),
    "string":     ("#3a5c1d", 22),
    "number":     ("#8a2f5c", 89),
    "constant":   ("#8a2f5c", 89),
    "function":   ("#1d5470", 24),
    "type":       ("#7a4a0c", 58),
    "tag":        ("#9a3a10", 88),
    "attribute":  ("#6a4a1c", 58),
    "operator":   ("#4a3423", 58),
    "docComment": ("#5e5a2a", 58),
    "linenr":     ("#6e5844", 240),
    "error":      ("#a21d17", 124),
    "warning":    ("#7a4f00", 58),
    "info":       ("#1d5470", 24),
}

# --- xterm-256 fallback surfaces (vim without termguicolors) ----------------
C256 = {"bg": 230, "curline": 224, "gutter": 223, "selection": 223, "statusline": 180}


def hexcol(name):
    return TOKENS[name][0]


def lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def _xterm():
    base = ["#000000", "#800000", "#008000", "#808000", "#000080", "#800080", "#008080", "#c0c0c0",
            "#808080", "#ff0000", "#00ff00", "#ffff00", "#0000ff", "#ff00ff", "#00ffff", "#ffffff"]
    lv = [0, 95, 135, 175, 215, 255]
    cube = ["#%02x%02x%02x" % (lv[r], lv[g], lv[b]) for r in range(6) for g in range(6) for b in range(6)]
    grey = ["#%02x%02x%02x" % (((8 + 10 * i),) * 3) for i in range(24)]
    return base + cube + grey


XTERM = _xterm()

# UI pairs (foreground, background, label) checked for the IDE theme and vim UI
UI_PAIRS = [
    (hexcol("text"), CEDAR, "ink on cedar (tool window headers, tab strip)"),
    (hexcol("text"), PAPER, "ink on paper (panels, popups)"),
    (hexcol("text"), FIELD, "ink on field (inputs, menus)"),
    (hexcol("text"), SELECTION, "ink on ember tint (selected rows)"),
    (hexcol("comment"), CEDAR, "muted text on cedar (inactive tabs, hints)"),
    (hexcol("comment"), PAPER, "muted text on paper"),
    (hexcol("linenr"), GUTTER, "line numbers on gutter"),
    (hexcol("text"), SEARCH, "ink on search match"),
    ("#ffffff", EMBER_DARK, "white on dark ember (default button)"),
    (hexcol("function"), PAPER, "links on paper"),
    (hexcol("linenr"), SELECTION, "unused code (JetBrains) on selection"),
    ("#6a3d7a", SELECTION, "visited link on selection"),
    (hexcol("text"), "#f0b07a", "ink on current search match (Vim IncSearch)"),
    (hexcol("error"), "#f6d6cf", "error text on error background"),
    (hexcol("comment"), "#ecdcc4", "inlay hints / folded text"),
    ("#1f5f5b", SELECTION, "terminal cyan on selection (worst ANSI color)"),
]


def report():
    rows, bad = [], 0
    surfaces = (BG, CURLINE, SELECTION, GUTTER)
    for k, (h, i) in TOKENS.items():
        r = [ratio(h, s) for s in surfaces]
        r256 = [ratio(XTERM[i], XTERM[C256[s]]) for s in ("bg", "curline", "selection")]
        ok = min(r) >= 4.5 and min(r256) >= 4.5
        bad += not ok
        rows.append((k, h, r, i, r256, ok))
    ui = []
    for fg, bg, label in UI_PAIRS:
        r = ratio(fg, bg)
        bad += r < 4.5
        ui.append((label, fg, bg, r))
    caret = ratio(CARET, BG)
    bad += caret < 3
    return rows, ui, caret, bad


if __name__ == "__main__":
    rows, ui, caret, bad = report()
    print(f"{'token':<11} {'hex':<8} {'bg':>6} {'row':>6} {'sel':>6} {'gut':>6} | 256 {'idx':>3} {'bg':>6} {'row':>6} {'sel':>6}")
    for k, h, r, i, r256, ok in rows:
        print(f"{k:<11} {h:<8} " + " ".join(f"{x:6.2f}" for x in r) + f" | {i:>7} " + " ".join(f"{x:6.2f}" for x in r256) + ("" if ok else "  <-- FAIL"))
    print()
    for label, fg, bg, r in ui:
        print(f"{r:6.2f}  {fg} on {bg}  {label}" + ("" if r >= 4.5 else "  <-- FAIL"))
    print(f"{caret:6.2f}  caret {CARET} on {BG} (non-text, needs 3:1)")
    print("ALL PASS" if not bad else f"{bad} FAIL")
    sys.exit(1 if bad else 0)
