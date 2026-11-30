#!/usr/bin/env python3
"""Build every Sauna Cedar port from tools/palette.py.

  python3 tools/build.py          -> jetbrains/src/**, jetbrains/dist/sauna-cedar-<ver>.jar,
                                     vim/colors/sauna_cedar.vim, CONTRAST.md
Fails (exit 1) if the contrast check fails.
"""
import json, os, re, sys, zipfile, datetime
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import palette as P  # noqa: E402

VERSION = "1.0.0"
HUB = "https://diveluxsaunahat.com/pages/sauna-tools"
REPO = "https://github.com/divelux/sauna-cedar-themes"
T = {k: v[0] for k, v in P.TOKENS.items()}
C = {k: v[1] for k, v in P.TOKENS.items()}


def h(x):  # "#aabbcc" -> "aabbcc" (IntelliJ scheme format)
    return x.lstrip("#").lower()


def write(rel, data, mode="w"):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, mode) as f:
        f.write(data)
    return path


# ---------------------------------------------------------------- JetBrains
def jb_theme_json():
    colors = {
        "wood": P.BG, "paper": P.PAPER, "field": P.FIELD, "cedar": P.CEDAR,
        "cedarLight": "#ecdcc4", "ink": T["text"], "muted": T["comment"],
        "ember": P.EMBER, "emberDark": P.EMBER_DARK, "emberTint": P.SELECTION,
        "emberTintInactive": "#f1e1cc", "border": P.BORDER, "borderDark": P.BORDER_DARK,
        "hover": "#ecdabe", "link": T["function"], "error": T["error"], "warning": T["warning"],
    }
    ui = {
        "*": {
            "background": "paper",
            "foreground": "ink",
            "infoForeground": "muted",
            "disabledForeground": "#8c7660",
            "selectionBackground": "emberTint",
            "selectionForeground": "ink",
            "selectionInactiveBackground": "emberTintInactive",
            "selectionBackgroundInactive": "emberTintInactive",
            "selectionInactiveForeground": "ink",
            "hoverBackground": "hover",
            "borderColor": "border",
            "separatorColor": "border",
            "focusColor": "ember",
            "focusedBorderColor": "ember",
            "inactiveBackground": "wood",
            "underlinedTabBackground": "wood",
            "underlineColor": "ember",
        },
        "MainWindow.background": "cedar",
        "MainToolbar.background": "cedar",
        "MainToolbar.inactiveBackground": "cedarLight",
        "MainToolbar.Icon.hoverBackground": "hover",
        "MainToolbar.Dropdown.hoverBackground": "hover",
        "ToolWindow.Header.background": "cedarLight",
        "ToolWindow.Header.inactiveBackground": "cedarLight",
        "ToolWindow.background": "paper",
        "ToolWindow.Stripe.background": "cedar",
        "ToolWindow.Button.selectedBackground": "emberTint",
        "ToolWindow.Button.selectedForeground": "ink",
        "ToolWindow.HeaderTab.selectedInactiveBackground": "emberTintInactive",
        "ToolWindow.HeaderTab.underlineColor": "ember",
        "EditorTabs.background": "cedar",
        "EditorTabs.underlinedTabBackground": "wood",
        "EditorTabs.underlineColor": "ember",
        "EditorTabs.inactiveUnderlineColor": "borderDark",
        "EditorTabs.hoverBackground": "hover",
        "DefaultTabs.background": "cedarLight",
        "DefaultTabs.underlineColor": "ember",
        "DefaultTabs.underlinedTabBackground": "paper",
        "StatusBar.background": "cedar",
        "StatusBar.borderColor": "border",
        "StatusBar.Widget.hoverBackground": "hover",
        "NavBar.borderColor": "border",
        "Panel.background": "paper",
        "Editor.background": "wood",
        "EditorPane.background": "wood",
        "TextField.background": "field",
        "TextArea.background": "field",
        "ComboBox.background": "field",
        "ComboBox.nonEditableBackground": "field",
        "Popup.background": "field",
        "Popup.borderColor": "borderDark",
        "Popup.Header.activeBackground": "cedarLight",
        "Popup.Header.inactiveBackground": "cedarLight",
        "PopupMenu.background": "field",
        "Menu.background": "field",
        "MenuItem.background": "field",
        "MenuBar.background": "cedar",
        "List.background": "paper",
        "Tree.background": "paper",
        "Table.background": "paper",
        "Table.stripeColor": "#f7eddd",
        "Button.background": "field",
        "Button.startBorderColor": "borderDark",
        "Button.endBorderColor": "borderDark",
        "Button.default.startBackground": "emberDark",
        "Button.default.endBackground": "emberDark",
        "Button.default.foreground": "#ffffff",
        "Button.default.startBorderColor": "emberDark",
        "Button.default.endBorderColor": "emberDark",
        "Button.default.focusColor": "ember",
        "Component.borderColor": "borderDark",
        "Component.focusedBorderColor": "ember",
        "Component.focusColor": "ember",
        "Component.errorFocusColor": "error",
        "Component.warningFocusColor": "warning",
        "Link.activeForeground": "link",
        "Link.hoverForeground": "link",
        "Link.pressedForeground": "link",
        "Link.visitedForeground": "#6a3d7a",
        "ProgressBar.progressColor": "ember",
        "ProgressBar.indeterminateStartColor": "ember",
        "ProgressBar.indeterminateEndColor": "#f6b48a",
        "ScrollBar.Mac.thumbColor": "#b8936a80",
        "ScrollBar.Mac.hoverThumbColor": "#9c7a55b0",
        "ScrollBar.thumbColor": "#b8936a80",
        "ScrollBar.hoverThumbColor": "#9c7a55b0",
        "Notification.background": "field",
        "Notification.borderColor": "borderDark",
        "ToolTip.background": "field",
        "ToolTip.foreground": "ink",
        "ToolTip.borderColor": "borderDark",
        "SearchMatch.startBackground": P.SEARCH,
        "SearchMatch.endBackground": P.SEARCH,
        "Counter.background": "emberDark",
        "Counter.foreground": "#ffffff",
        "SidePanel.background": "wood",
        "Plugins.Tab.selectedBackground": "emberTint",
        "Plugins.Tab.hoverBackground": "hover",
        "Plugins.SearchField.background": "field",
        "VersionControl.Log.Commit.currentBranchBackground": "#efe2cd",
        "WelcomeScreen.background": "paper",
        "WelcomeScreen.Projects.background": "paper",
        "WelcomeScreen.SidePanel.background": "wood",
        "TitlePane.background": "cedar",
        "TitlePane.inactiveBackground": "cedarLight",
    }
    icons = {"ColorPalette": {
        "Actions.Red": "#c2402e", "Actions.Yellow": "#c98a1c", "Actions.Green": "#4f7a2c",
        "Actions.Blue": "#2a6e93", "Actions.Grey": "#6e5844", "Actions.GreyInline": "#8c7660",
        "Objects.Grey": "#8c7660", "Objects.Red": "#c2402e", "Objects.Yellow": "#d9a23a",
        "Objects.Green": "#5e8b3a", "Objects.Blue": "#3c7ea3", "Objects.Purple": "#8a4f9e",
        "Objects.Pink": "#c25b84", "Objects.YellowDark": "#a87a1a", "Objects.GreenAndroid": "#5e8b3a",
        "Objects.BlackText": "#2b1d12", "Objects.RedStatus": "#c2402e",
    }}
    return {
        "name": "Sauna Cedar",
        "dark": False,
        "author": "DIVELUX",
        "editorScheme": "/themes/SaunaCedar.xml",
        "colors": colors,
        "ui": ui,
        "icons": icons,
    }


def _attr(name, fg=None, bg=None, font=None, effect=None, effect_type=None, err_stripe=None):
    o = [f'    <option name="{name}">', "      <value>"]
    if fg: o.append(f'        <option name="FOREGROUND" value="{h(fg)}" />')
    if bg: o.append(f'        <option name="BACKGROUND" value="{h(bg)}" />')
    if font: o.append(f'        <option name="FONT_TYPE" value="{font}" />')
    if err_stripe: o.append(f'        <option name="ERROR_STRIPE_COLOR" value="{h(err_stripe)}" />')
    if effect: o.append(f'        <option name="EFFECT_COLOR" value="{h(effect)}" />')
    if effect_type is not None: o.append(f'        <option name="EFFECT_TYPE" value="{effect_type}" />')
    o += ["      </value>", "    </option>"]
    return "\n".join(o)


def jb_scheme_xml():
    BOLD, ITALIC = 1, 2
    WAVE, UNDERLINE, STRIKE, BOX = 2, 1, 3, 0
    colors = {
        "CARET_COLOR": P.CARET, "CARET_ROW_COLOR": P.CURLINE,
        "SELECTION_BACKGROUND": P.SELECTION, "SELECTION_FOREGROUND": None,
        "GUTTER_BACKGROUND": P.GUTTER, "LINE_NUMBERS_COLOR": T["linenr"],
        "LINE_NUMBER_ON_CARET_ROW_COLOR": T["text"], "INDENT_GUIDE": "#e3cfb1",
        "SELECTED_INDENT_GUIDE": P.BORDER_DARK, "SOFT_WRAP_SIGN_COLOR": P.BORDER_DARK,
        "RIGHT_MARGIN_COLOR": "#e3cfb1", "VISUAL_INDENT_GUIDE": "#e3cfb1",
        "WHITESPACES": "#cdb491", "TEARLINE_COLOR": P.BORDER, "SELECTED_TEARLINE_COLOR": P.BORDER_DARK,
        "METHOD_SEPARATORS_COLOR": P.BORDER, "CONSOLE_BACKGROUND_KEY": P.BG,
        "DOCUMENTATION_COLOR": P.PAPER, "LOOKUP_COLOR": P.FIELD, "NOTIFICATION_BACKGROUND": P.FIELD,
        "INFORMATION_HINT": P.FIELD, "QUESTION_HINT": P.FIELD, "ERROR_HINT": "#f6d6cf",
        "ADDED_LINES_COLOR": "#8fb46a", "MODIFIED_LINES_COLOR": "#8fb0c9",
        "DELETED_LINES_COLOR": "#c49a86", "WHITESPACES_MODIFIED_LINES_COLOR": "#c9b38d",
        "IGNORED_ADDED_LINES_BORDER_COLOR": "#8fb46a", "IGNORED_MODIFIED_LINES_BORDER_COLOR": "#8fb0c9",
        "IGNORED_DELETED_LINES_BORDER_COLOR": "#c49a86", "FOLDED_TEXT_BORDER_COLOR": P.BORDER_DARK,
        "ANNOTATIONS_COLOR": T["comment"], "READONLY_BACKGROUND": "#f1e4cf",
        "READONLY_FRAGMENT_BACKGROUND": "#f1e4cf", "BREADCRUMBS_DEFAULT": None,
        "ScrollBar.Mac.thumbColor": "b8936a80", "ScrollBar.Mac.hoverThumbColor": "9c7a55b0",
        "FILESTATUS_ADDED": "3a5c1d", "FILESTATUS_MODIFIED": "1d5470", "FILESTATUS_DELETED": "6e5844",
        "FILESTATUS_UNKNOWN": "a21d17", "FILESTATUS_IGNORED": "7a4f00",
        "VCS_ANNOTATIONS_COLOR_1": "#f6e2c4", "VCS_ANNOTATIONS_COLOR_2": "#f3dcbb",
        "VCS_ANNOTATIONS_COLOR_3": "#f0d6b2", "VCS_ANNOTATIONS_COLOR_4": "#edd0a9", "VCS_ANNOTATIONS_COLOR_5": "#eacaa0",
    }
    col = []
    for k, v in colors.items():
        val = "" if v is None else h(v)
        col.append(f'    <option name="{k}" value="{val}" />')
    a = []
    A = lambda *x, **kw: a.append(_attr(*x, **kw))
    A("TEXT", fg=T["text"], bg=P.BG)
    A("DEFAULT_KEYWORD", fg=T["keyword"], font=BOLD)
    A("DEFAULT_STRING", fg=T["string"])
    A("DEFAULT_NUMBER", fg=T["number"])
    A("DEFAULT_CONSTANT", fg=T["constant"], font=ITALIC)
    A("DEFAULT_PREDEFINED_SYMBOL", fg=T["constant"])
    A("DEFAULT_LINE_COMMENT", fg=T["comment"], font=ITALIC)
    A("DEFAULT_BLOCK_COMMENT", fg=T["comment"], font=ITALIC)
    A("DEFAULT_DOC_COMMENT", fg=T["docComment"], font=ITALIC)
    A("DEFAULT_DOC_COMMENT_TAG", fg=T["docComment"], font=BOLD + ITALIC)
    A("DEFAULT_DOC_COMMENT_TAG_VALUE", fg=T["type"], font=ITALIC)
    A("DEFAULT_DOC_MARKUP", fg=T["docComment"])
    A("DEFAULT_FUNCTION_DECLARATION", fg=T["function"], font=BOLD)
    A("DEFAULT_FUNCTION_CALL", fg=T["function"])
    A("DEFAULT_INSTANCE_METHOD", fg=T["function"])
    A("DEFAULT_STATIC_METHOD", fg=T["function"], font=ITALIC)
    A("DEFAULT_CLASS_NAME", fg=T["type"], font=BOLD)
    A("DEFAULT_CLASS_REFERENCE", fg=T["type"])
    A("DEFAULT_INTERFACE_NAME", fg=T["type"], font=ITALIC)
    A("DEFAULT_IDENTIFIER", fg=T["text"])
    A("DEFAULT_LOCAL_VARIABLE", fg=T["text"])
    A("DEFAULT_PARAMETER", fg=T["attribute"])
    A("DEFAULT_REASSIGNED_LOCAL_VARIABLE", fg=T["text"], effect=T["comment"], effect_type=UNDERLINE)
    A("DEFAULT_INSTANCE_FIELD", fg=T["number"])
    A("DEFAULT_STATIC_FIELD", fg=T["number"], font=ITALIC)
    A("DEFAULT_GLOBAL_VARIABLE", fg=T["number"], font=ITALIC)
    A("DEFAULT_OPERATION_SIGN", fg=T["operator"])
    A("DEFAULT_BRACES", fg=T["operator"])
    A("DEFAULT_BRACKETS", fg=T["operator"])
    A("DEFAULT_PARENTHS", fg=T["operator"])
    A("DEFAULT_COMMA", fg=T["operator"])
    A("DEFAULT_SEMICOLON", fg=T["operator"])
    A("DEFAULT_DOT", fg=T["operator"])
    A("DEFAULT_METADATA", fg=T["warning"])
    A("DEFAULT_LABEL", fg=T["keyword"], font=ITALIC)
    A("DEFAULT_TAG", fg=T["tag"])
    A("DEFAULT_ATTRIBUTE", fg=T["attribute"])
    A("DEFAULT_ENTITY", fg=T["number"])
    A("DEFAULT_VALID_STRING_ESCAPE", fg=T["keyword"], font=BOLD)
    A("DEFAULT_INVALID_STRING_ESCAPE", fg=T["error"], effect=T["error"], effect_type=WAVE)
    A("DEFAULT_TEMPLATE_LANGUAGE_COLOR", fg=T["text"], bg="#f1e3cd")
    A("DEFAULT_KEYWORD_ALT", fg=T["keyword"])
    A("ERRORS_ATTRIBUTES", effect=T["error"], effect_type=WAVE, err_stripe=T["error"])
    A("WRONG_REFERENCES_ATTRIBUTES", fg=T["error"], err_stripe=T["error"])
    A("WARNING_ATTRIBUTES", bg="#f5e3b9", effect="#c98a1c", effect_type=WAVE, err_stripe="#c98a1c")
    A("WEAK_WARNING_ATTRIBUTES", effect="#c9a982", effect_type=WAVE, err_stripe="#c9a982")
    A("INFO_ATTRIBUTES", effect=T["info"], effect_type=WAVE)
    A("NOT_USED_ELEMENT_ATTRIBUTES", fg=T["linenr"])
    A("DEPRECATED_ATTRIBUTES", effect=T["text"], effect_type=STRIKE)
    A("MARKED_FOR_REMOVAL_ATTRIBUTES", effect=T["error"], effect_type=STRIKE)
    A("BAD_CHARACTER", bg="#f6d6cf")
    A("MATCHED_BRACE_ATTRIBUTES", bg="#efd2a8", font=BOLD)
    A("UNMATCHED_BRACE_ATTRIBUTES", bg="#f6d6cf")
    A("SEARCH_RESULT_ATTRIBUTES", bg=P.SEARCH, err_stripe="#c98a1c")
    A("WRITE_SEARCH_RESULT_ATTRIBUTES", bg="#f0c493", err_stripe=P.EMBER)
    A("TEXT_SEARCH_RESULT_ATTRIBUTES", bg=P.SEARCH, err_stripe="#c98a1c")
    A("IDENTIFIER_UNDER_CARET_ATTRIBUTES", bg="#ebd9bc", err_stripe=P.BORDER_DARK)
    A("WRITE_IDENTIFIER_UNDER_CARET_ATTRIBUTES", bg="#f0d2b4", err_stripe=P.EMBER)
    A("HYPERLINK_ATTRIBUTES", fg=T["function"], effect=T["function"], effect_type=UNDERLINE)
    A("FOLLOWED_HYPERLINK_ATTRIBUTES", fg="#6a3d7a", effect="#6a3d7a", effect_type=UNDERLINE)
    A("CTRL_CLICKABLE", fg=T["function"], effect=T["function"], effect_type=UNDERLINE)
    A("TODO_DEFAULT_ATTRIBUTES", fg=T["function"], font=BOLD + ITALIC, err_stripe=T["function"])
    A("INJECTED_LANGUAGE_FRAGMENT", bg="#f1e3cd")
    A("FOLDED_TEXT_ATTRIBUTES", fg=T["comment"], bg="#ecdcc4")
    A("BREAKPOINT_ATTRIBUTES", bg="#f3d2c6", err_stripe="#c2402e")
    A("EXECUTIONPOINT_ATTRIBUTES", bg="#d6e2c4")
    A("INLAY_DEFAULT", fg=T["comment"], bg="#ecdcc4")
    A("INLAY_TEXT_WITHOUT_BACKGROUND", fg=T["comment"])
    A("INLINE_PARAMETER_HINT", fg=T["comment"], bg="#ecdcc4")
    A("INLINE_PARAMETER_HINT_CURRENT", fg=T["text"], bg=P.SELECTION)
    A("INLINE_PARAMETER_HINT_HIGHLIGHTED", fg=T["text"], bg="#ecdcc4")
    A("CONSOLE_NORMAL_OUTPUT", fg=T["text"])
    A("CONSOLE_ERROR_OUTPUT", fg=T["error"])
    A("CONSOLE_SYSTEM_OUTPUT", fg=T["comment"])
    A("CONSOLE_USER_INPUT", fg=T["string"], font=ITALIC)
    A("LOG_ERROR_OUTPUT", fg=T["error"])
    A("LOG_WARNING_OUTPUT", fg=T["warning"])
    A("LOG_INFO_OUTPUT", fg=T["text"])
    A("LOG_DEBUG_OUTPUT", fg=T["comment"])
    A("LOG_VERBOSE_OUTPUT", fg=T["comment"])
    ansi = {"BLACK": "#2b1d12", "RED": T["error"], "GREEN": T["string"], "YELLOW": T["warning"],
            "BLUE": T["function"], "MAGENTA": T["number"], "CYAN": "#1f5f5b", "GRAY": "#65503b",
            "DARKGRAY": "#4a3423", "RED_BRIGHT": "#8a1712", "GREEN_BRIGHT": "#2f4c17",
            "YELLOW_BRIGHT": "#6b4500", "BLUE_BRIGHT": "#16455c", "MAGENTA_BRIGHT": "#73264c",
            "CYAN_BRIGHT": "#184e4b", "WHITE": "#4a3423"}
    for k, v in ansi.items():
        A(f"CONSOLE_{k}_OUTPUT", fg=v)
    # markup / languages that read colours from their own keys
    A("MARKDOWN_HEADER_LEVEL_1", fg=T["keyword"], font=BOLD)
    A("MARKDOWN_HEADER_LEVEL_2", fg=T["keyword"], font=BOLD)
    A("MARKDOWN_HEADER_LEVEL_3", fg=T["keyword"], font=BOLD)
    A("MARKDOWN_CODE_SPAN", fg=T["string"], bg="#f1e3cd")
    A("MARKDOWN_LINK_TEXT", fg=T["function"], effect=T["function"], effect_type=UNDERLINE)
    A("XML_TAG_NAME", fg=T["tag"])
    A("XML_ATTRIBUTE_NAME", fg=T["attribute"])
    A("HTML_TAG_NAME", fg=T["tag"])
    A("HTML_ATTRIBUTE_NAME", fg=T["attribute"])
    A("CSS.PROPERTY_NAME", fg=T["attribute"])
    A("CSS.PROPERTY_VALUE", fg=T["text"])
    A("CSS.TAG_NAME", fg=T["tag"])
    A("JSON.PROPERTY_KEY", fg=T["function"])
    A("YAML_SCALAR_KEY", fg=T["function"])
    A("PY.DECORATOR", fg=T["warning"])
    A("PY.SELF_PARAMETER", fg=T["keyword"], font=ITALIC)
    A("PY.BUILTIN_NAME", fg=T["keyword"])
    A("PY.KEYWORD_ARGUMENT", fg=T["attribute"])
    A("DIFF_INSERTED", bg="#dfe8cb", err_stripe="#8fb46a")
    A("DIFF_MODIFIED", bg="#dce6ee", err_stripe="#8fb0c9")
    A("DIFF_DELETED", bg="#ead8cc", err_stripe="#c49a86")
    A("DIFF_CONFLICT", bg="#f3dcb8", err_stripe="#c98a1c")
    defined = {re.search(r'name="([^"]+)"', x).group(1) for x in a if 'name="' in x}
    a.append("    <!--parent-->")
    for k, fg, other in parent_overrides(defined):
        o = [f'    <option name="{escape(k, {chr(34): "&quot;"})}">', "      <value>", f'        <option name="FOREGROUND" value="{h(fg)}" />']
        for n, val in other.items():
            o.append(f'        <option name="{n}" value="{val}" />')
        o += ["      </value>", "    </option>"]
        a.append("\n".join(o))
    meta = "\n".join([
        "  <metaInfo>",
        '    <property name="created">2026-11-30T00:00:00</property>',
        '    <property name="ide">idea</property>',
        '    <property name="ideVersion">2024.3.0.0</property>',
        '    <property name="originalScheme">Sauna Cedar</property>',
        "  </metaInfo>",
    ])
    return ('<scheme name="Sauna Cedar" version="142" parent_scheme="Default">\n' + meta + "\n"
            '  <option name="LINE_SPACING" value="1.2" />\n'
            "  <colors>\n" + "\n".join(col) + "\n  </colors>\n"
            "  <attributes>\n" + "\n".join(a) + "\n  </attributes>\n</scheme>\n")



# keys inherited from the parent "Default" scheme (see tools/audit_parent.py)
SKIP_PREFIX = ("LINE_FULL_COVERAGE", "LINE_NONE_COVERAGE", "LINE_PARTIAL_COVERAGE", "INVISIBLE_INLAY_BUTTON",
               "COMPOSE_INVISIBLE_PORT_BUTTON", "INLINE_PROMPT_PROGRESS", "Unresolved reference access")
ANSI_MAP = {"BLACK": "text", "RED": "error", "GREEN": "string", "YELLOW": "warning", "BLUE": "function",
            "MAGENTA": "number", "CYAN": "#1f5f5b", "WHITE": "comment"}
ANSI_BRIGHT = {"BLACK": "#4a3423", "RED": "#8a1712", "GREEN": "#2f4c17", "YELLOW": "#6b4500", "BLUE": "#16455c",
               "MAGENTA": "#73264c", "CYAN": "#184e4b", "WHITE": "#4a3423"}
DROP_BG = {"MARKDOWN_HEADER"}
SPECIAL = {
    "RAINBOW_COLOR0": "number", "RAINBOW_COLOR1": "function", "RAINBOW_COLOR2": "warning",
    "RAINBOW_COLOR3": "string", "RAINBOW_COLOR4": "keyword",
    "DEBUGGER_INLINED_VALUES": "comment", "DEBUGGER_INLINED_VALUES_EXECUTION_LINE": "comment",
    "DEBUGGER_INLINED_VALUES_MODIFIED": "warning", "INLINE_SUGGESTION": "linenr", "INLINE_PROMPT": "function",
    "INLAY_BUTTON_DEFAULT": "comment", "INLAY_BUTTON_FOCUSED": "text", "INLAY_BUTTON_HOVERED": "text",
    "INLAY_BUTTON_HINT": "comment", "DOC_TIPS_SHORTCUT": "comment", "DELETED_TEXT_ATTRIBUTES": "linenr",
    "COMPOSE_SERVICE_STATUS_ERROR": "error", "COMPOSE_SERVICE_STATUS_SUCCESS": "string",
    "COMPOSE_SERVICE_STATUS_NEUTRAL": "comment", "KUBERNETES_POD_STATUS_ERROR": "error",
    "KUBERNETES_POD_STATUS_SUCCESS": "string", "KUBERNETES_POD_STATUS_OTHER": "comment",
    "JS.LOCAL_VARIABLE": "text", "MARKDOWN_HEADER": "keyword",
}


def parent_overrides(defined):
    """(key, fg, other-options) for every inherited key we re-color; other options are kept as in Default."""
    path = os.path.join(HERE, "parent_keys.json")
    out = []
    for k, v in json.load(open(path)).items():
        if k in defined or k.startswith(SKIP_PREFIX):
            continue
        tok = SPECIAL.get(k)
        if tok is None and k.startswith("BLOCK_TERMINAL_"):
            name = k[len("BLOCK_TERMINAL_"):]
            base = name.replace("_BRIGHT", "")
            if base in ANSI_MAP:
                tok = ANSI_BRIGHT[base] if name.endswith("_BRIGHT") else ANSI_MAP[base]
            else:
                tok = None if v["contrast_default_on_ours"] >= 4.5 else "text"
        if tok is None:
            tok = v["token"] or ("text" if v["contrast_default_on_ours"] < 4.5 else None)
        if tok is None:
            continue
        fg = tok if tok.startswith("#") else T[tok]
        other = dict(v["other"])
        if k in DROP_BG:
            other.pop("BACKGROUND", None)
        out.append((k, fg, other))
    return out


def parent_report():
    """Contrast of each re-colored inherited key. Text drawn on its own solid background is checked
    against it; ANSI and status-badge keys (their BACKGROUND is a separate color role) and keys without
    a background are checked against the editor background, caret row and selection."""
    defined = set(re.findall(r'<option name="([^"]+)">\n      <value>', jb_scheme_xml().split("<!--parent-->")[0]))
    rows = []
    for k, fg, other in parent_overrides(defined):
        b = other.get("BACKGROUND")
        own = b and len(b) == 6 and not k.startswith(("BLOCK_TERMINAL_", "COMPOSE_", "KUBERNETES_"))
        bgs = ["#" + b] if own else [P.BG, P.CURLINE, P.SELECTION]
        rows.append((k, fg, min(P.ratio(fg, x) for x in bgs), bgs[0] if own else "editor"))
    return rows

DESCRIPTION = f"""
<p>A warm light theme in cedar and pale wood tones, with dark ink text and one ember accent.</p>
<p>Sauna Cedar is a light UI theme plus a matching editor color scheme for JetBrains IDEs.
The window chrome is pale cedar, the editor is light wood, and the accent color marks only
the active tab, focus rings and the caret.</p>
<ul>
  <li>Readable first: every code token passes WCAG AA contrast (at least 4.5:1) on the editor
      background, the caret row and the selection. Plain text is about 13.7:1.</li>
  <li>Calm syntax colors: rust keywords, moss strings, deep blue functions, plum numbers and
      constants, italic brown comments.</li>
  <li>Soft ember-tint selection with dark text, never a loud fill.</li>
  <li>Colors only: no code, no settings, nothing collected.</li>
</ul>
<p>To switch: <b>Settings | Appearance &amp; Behavior | Appearance | Theme</b>, choose <b>Sauna Cedar</b>.
The editor scheme is applied with the theme and can also be picked in <b>Editor | Color Scheme</b>.</p>
<p>Source code, contrast table and a Vim port of the same palette:
<a href="{REPO}">github.com/divelux/sauna-cedar-themes</a> (MIT license).</p>
<p>Made by DIVELUX, a small family brand in Irvine, California.
More free sauna tools: <a href="{HUB}">diveluxsaunahat.com/pages/sauna-tools</a>.</p>
"""

CHANGE_NOTES = """
<p>1.0.0: First release. Light UI theme and editor color scheme with WCAG AA contrast for all code tokens.</p>
"""


def jb_plugin_xml():
    return f"""<idea-plugin>
  <id>com.diveluxsaunahat.saunacedar</id>
  <name>Sauna Cedar</name>
  <version>{VERSION}</version>
  <vendor url="{HUB}" email="diveluxstore@gmail.com">DIVELUX</vendor>
  <idea-version since-build="233"/>
  <description><![CDATA[{DESCRIPTION}]]></description>
  <change-notes><![CDATA[{CHANGE_NOTES}]]></change-notes>
  <depends>com.intellij.modules.platform</depends>
  <extensions defaultExtensionNs="com.intellij">
    <themeProvider id="5c3f9a2e-7d41-4b8e-9a63-2f1d0e8b6c47" path="/themes/SaunaCedar.theme.json"/>
  </extensions>
</idea-plugin>
"""


PLUGIN_ICON = """<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 40 40">
  <rect x="2" y="2" width="36" height="36" rx="6" fill="#e6cfae"/>
  <path d="M2 13h36M2 24h36" stroke="#b8936a" stroke-width="1.5"/>
  <path d="M9 7.5c4 1.2 8 1.2 12 0M14 18.5c5 1.4 10 1.4 15 0M7 29.5c4 1.3 9 1.3 13 0" fill="none" stroke="#c9a982" stroke-width="1.2" stroke-linecap="round"/>
  <circle cx="29" cy="30" r="5" fill="#f0762e"/>
  <rect x="2.75" y="2.75" width="34.5" height="34.5" rx="5.5" fill="none" stroke="#9c7a55" stroke-width="1.5"/>
</svg>
"""


def build_jetbrains():
    src = "jetbrains/src"
    write(f"{src}/META-INF/plugin.xml", jb_plugin_xml())
    write(f"{src}/META-INF/pluginIcon.svg", PLUGIN_ICON)
    write(f"{src}/themes/SaunaCedar.theme.json", json.dumps(jb_theme_json(), indent=2) + "\n")
    write(f"{src}/themes/SaunaCedar.xml", jb_scheme_xml())
    # stand-alone copy of the editor scheme for "Import Scheme" (.icls is the same XML)
    write("jetbrains/SaunaCedar.icls", jb_scheme_xml())
    os.makedirs(os.path.join(ROOT, "jetbrains/dist"), exist_ok=True)
    jar = os.path.join(ROOT, f"jetbrains/dist/sauna-cedar-{VERSION}.jar")
    fixed = (2026, 11, 30, 0, 0, 0)
    with zipfile.ZipFile(jar, "w", zipfile.ZIP_DEFLATED) as z:
        zi = zipfile.ZipInfo("META-INF/MANIFEST.MF", fixed)
        z.writestr(zi, "Manifest-Version: 1.0\r\nCreated-By: DIVELUX build.py\r\n\r\n", zipfile.ZIP_DEFLATED)
        for rel in ("META-INF/plugin.xml", "META-INF/pluginIcon.svg",
                    "themes/SaunaCedar.theme.json", "themes/SaunaCedar.xml"):
            with open(os.path.join(ROOT, src, rel), "rb") as f:
                z.writestr(zipfile.ZipInfo(rel, fixed), f.read(), zipfile.ZIP_DEFLATED)
    return jar


# ---------------------------------------------------------------------- Vim
def build_vim():
    X = P.XTERM
    c = P.C256
    groups = []  # (group, fg_key_or_hex, bg, attrs, ctermfg, ctermbg)

    def g(name, fg=None, bg=None, attr=None, cfg=None, cbg=None, sp=None):
        groups.append((name, fg, bg, attr, cfg, cbg, sp))

    bg, cur, gut, sel = P.BG, P.CURLINE, P.GUTTER, P.SELECTION
    g("Normal", T["text"], bg, None, C["text"], c["bg"])
    g("Comment", T["comment"], None, "italic", C["comment"])
    g("Constant", T["constant"], None, None, C["constant"])
    g("String", T["string"], None, None, C["string"])
    g("Character", T["string"], None, None, C["string"])
    g("Number", T["number"], None, None, C["number"])
    g("Boolean", T["constant"], None, "bold", C["constant"])
    g("Float", T["number"], None, None, C["number"])
    g("Identifier", T["text"], None, None, C["text"])
    g("Function", T["function"], None, None, C["function"])
    g("Statement", T["keyword"], None, "bold", C["keyword"])
    g("Conditional", T["keyword"], None, "bold", C["keyword"])
    g("Repeat", T["keyword"], None, "bold", C["keyword"])
    g("Label", T["keyword"], None, None, C["keyword"])
    g("Operator", T["operator"], None, None, C["operator"])
    g("Keyword", T["keyword"], None, "bold", C["keyword"])
    g("Exception", T["keyword"], None, "bold", C["keyword"])
    g("PreProc", T["warning"], None, None, C["warning"])
    g("Include", T["keyword"], None, None, C["keyword"])
    g("Define", T["keyword"], None, None, C["keyword"])
    g("Macro", T["warning"], None, None, C["warning"])
    g("PreCondit", T["warning"], None, None, C["warning"])
    g("Type", T["type"], None, None, C["type"])
    g("StorageClass", T["keyword"], None, None, C["keyword"])
    g("Structure", T["type"], None, "bold", C["type"])
    g("Typedef", T["type"], None, None, C["type"])
    g("Special", T["attribute"], None, None, C["attribute"])
    g("SpecialChar", T["keyword"], None, "bold", C["keyword"])
    g("Tag", T["tag"], None, None, C["tag"])
    g("Delimiter", T["operator"], None, None, C["operator"])
    g("SpecialComment", T["docComment"], None, "italic", C["docComment"])
    g("Debug", T["error"], None, None, C["error"])
    g("Underlined", T["function"], None, "underline", C["function"])
    g("Ignore", "#b8936a", None, None, 180)
    g("Error", T["error"], "#f6d6cf", "bold", C["error"], 224)
    g("Todo", T["function"], None, "bold,italic", C["function"])
    g("Title", T["keyword"], None, "bold", C["keyword"])
    g("Directory", T["function"], None, "bold", C["function"])
    # UI
    g("Cursor", bg, P.CARET, None, 230, 166)
    g("lCursor", bg, P.CARET, None, 230, 166)
    g("CursorLine", None, cur, "NONE", None, c["curline"])
    g("CursorColumn", None, cur, None, None, c["curline"])
    g("ColorColumn", None, "#efdcc0", None, None, c["curline"])
    g("LineNr", T["linenr"], gut, None, C["linenr"], c["gutter"])
    g("CursorLineNr", T["text"], cur, "bold", C["text"], c["curline"])
    g("SignColumn", T["linenr"], gut, None, C["linenr"], c["gutter"])
    g("FoldColumn", T["linenr"], gut, None, C["linenr"], c["gutter"])
    g("Folded", T["comment"], "#ecdcc4", "italic", C["comment"], c["gutter"])
    g("VertSplit", P.BORDER_DARK, P.CEDAR, "NONE", 137, 180)
    g("StatusLine", T["text"], P.CEDAR, "bold", C["text"], 180)
    g("StatusLineNC", T["comment"], "#ecdcc4", "NONE", 52, 223)
    g("TabLine", T["comment"], P.CEDAR, "NONE", 52, 180)
    g("TabLineFill", None, P.CEDAR, "NONE", None, 180)
    g("TabLineSel", T["text"], bg, "bold", C["text"], c["bg"])
    g("Pmenu", T["text"], P.FIELD, None, C["text"], 255)
    g("PmenuSel", T["text"], sel, "bold", C["text"], c["selection"])
    g("PmenuSbar", None, "#ecdcc4", None, None, 223)
    g("PmenuThumb", None, P.BORDER_DARK, None, None, 137)
    g("Visual", None, sel, None, None, c["selection"])
    g("VisualNOS", None, sel, "underline", None, c["selection"])
    g("Search", T["text"], P.SEARCH, None, C["text"], 222)
    g("IncSearch", T["text"], "#f0b07a", "NONE", C["text"], 215)
    g("CurSearch", T["text"], "#f0b07a", "bold", C["text"], 215)
    g("MatchParen", T["text"], "#efd2a8", "bold", C["text"], 223)
    g("NonText", "#b8936a", None, None, 180)
    g("EndOfBuffer", "#c9a982", None, None, 180)
    g("SpecialKey", "#b8936a", None, None, 180)
    g("Whitespace", "#cdb491", None, None, 180)
    g("Conceal", T["comment"], None, None, C["comment"])
    g("ErrorMsg", T["error"], None, "bold", C["error"])
    g("WarningMsg", T["warning"], None, "bold", C["warning"])
    g("MoreMsg", T["string"], None, "bold", C["string"])
    g("ModeMsg", T["text"], None, "bold", C["text"])
    g("Question", T["string"], None, "bold", C["string"])
    g("WildMenu", T["text"], sel, "bold", C["text"], c["selection"])
    g("QuickFixLine", None, sel, "bold", None, c["selection"])
    g("DiffAdd", None, "#dfe8cb", None, None, 194)
    g("DiffChange", None, "#dce6ee", None, None, 255)
    g("DiffDelete", T["error"], "#ead8cc", None, C["error"], 224)
    g("DiffText", None, "#c5d6e4", "bold", None, 153)
    g("SpellBad", None, None, "undercurl", None, None, T["error"])
    g("SpellCap", None, None, "undercurl", None, None, T["info"])
    g("SpellRare", None, None, "undercurl", None, None, T["number"])
    g("SpellLocal", None, None, "undercurl", None, None, T["string"])
    g("ToolbarLine", None, P.CEDAR, None, None, 180)
    g("ToolbarButton", T["text"], "#ecdcc4", "bold", C["text"], 223)

    def hi(n, fg, bgc, attr, cfg, cbg, sp):
        p = [f"hi {n}"]
        p.append(f"guifg={fg}" if fg else "guifg=NONE")
        p.append(f"guibg={bgc}" if bgc else "guibg=NONE")
        a = attr or "NONE"
        p.append(f"gui={a}")
        ca = a.replace("undercurl", "underline")
        p.append(f"cterm={ca}")
        p.append(f"ctermfg={cfg}" if cfg is not None else "ctermfg=NONE")
        p.append(f"ctermbg={cbg}" if cbg is not None else "ctermbg=NONE")
        if sp:
            p.append(f"guisp={sp}")
        return " ".join(p)

    lines = [
        '" Name:        Sauna Cedar',
        '" Description: Warm light color scheme in cedar and pale wood tones, dark ink text,',
        '"              one ember accent. Every syntax color passes WCAG AA (4.5:1).',
        '" Author:      DIVELUX <diveluxstore@gmail.com>',
        f'" Website:     {HUB}',
        f'" Source:      {REPO}',
        f'" Version:     {VERSION}',
        '" License:     MIT',
        '"',
        '" True color (gui / termguicolors) uses the exact palette; 256-color terminals',
        '" get a tested fallback (also >= 4.5:1 on its own background).',
        "",
        "set background=light",
        "hi clear",
        'if exists("syntax_on")',
        "  syntax reset",
        "endif",
        "let g:colors_name = 'sauna_cedar'",
        "",
    ]
    lines += [hi(*x) for x in groups]
    lines += [
        "",
        '" Neovim / LSP diagnostics and Tree-sitter fallbacks',
        "hi link WinSeparator VertSplit",
        "hi link NormalFloat Pmenu",
        "hi link FloatBorder VertSplit",
        "if has('nvim')",
        "hi link @variable Identifier",
        "hi link @property Special",
        "hi link @parameter Special",
        "hi link @variable.parameter Special",
        "hi link @function.builtin Function",
        "hi link @constructor Type",
        "hi link @punctuation Delimiter",
        "hi link @tag.attribute Special",
        "hi link @text.title Title",
        "hi link @markup.heading Title",
        "hi link @text.uri Underlined",
        "hi link @markup.link.url Underlined",
        "endif",
        f"hi DiagnosticError guifg={T['error']} ctermfg={C['error']}",
        f"hi DiagnosticWarn guifg={T['warning']} ctermfg={C['warning']}",
        f"hi DiagnosticInfo guifg={T['info']} ctermfg={C['info']}",
        f"hi DiagnosticHint guifg={T['comment']} ctermfg={C['comment']}",
        f"hi DiagnosticUnderlineError gui=undercurl cterm=underline guisp={T['error']}",
        f"hi DiagnosticUnderlineWarn gui=undercurl cterm=underline guisp=#c98a1c",
        f"hi DiagnosticUnderlineInfo gui=undercurl cterm=underline guisp={T['info']}",
        f"hi DiagnosticUnderlineHint gui=undercurl cterm=underline guisp={T['comment']}",
        "",
        '" Terminal (:terminal) colors, all readable on the light background',
        "let s:ansi = ['#2b1d12', '%s', '%s', '%s', '%s', '%s', '#1f5f5b', '#65503b',"
        % (T["error"], T["string"], T["warning"], T["function"], T["number"]),
        "      \\ '#4a3423', '#8a1712', '#2f4c17', '#6b4500', '#16455c', '#73264c', '#184e4b', '#4a3423']",
        "if has('nvim')",
        "  for s:i in range(16)",
        "    let g:terminal_color_{s:i} = s:ansi[s:i]",
        "  endfor",
        "elseif exists('*term_setansicolors')",
        "  let g:terminal_ansi_colors = s:ansi",
        "endif",
        "unlet s:ansi",
        "",
        '" vim: set sw=2 ts=2 et:',
    ]
    return write("vim/colors/sauna_cedar.vim", "\n".join(lines) + "\n")


def build_contrast_md():
    rows, ui, caret, bad = P.report()
    out = ["# Sauna Cedar contrast table", "",
           "WCAG 2.x contrast ratios, computed by `tools/palette.py` (relative luminance, sRGB).",
           "AA for normal text needs 4.5:1. Every row below passes.", "",
           f"Editor background `{P.BG}`, caret row `{P.CURLINE}`, selection `{P.SELECTION}`, gutter `{P.GUTTER}`.",
           "256-color (Vim without true color): background 230, cursor line 224, selection 223.", "",
           "| Token | Color | on background | on caret row | on selection | on gutter | 256 index | 256 worst |",
           "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for k, hx, r, i, r256, ok in rows:
        out.append(f"| {k} | `{hx}` | {r[0]:.2f} | {r[1]:.2f} | {r[2]:.2f} | {r[3]:.2f} | {i} | {min(r256):.2f} |")
    out += ["", "## Interface pairs (JetBrains theme, Vim UI)", "", "| Pair | Foreground | Background | Ratio |", "| --- | --- | --- | --- |"]
    for label, fg, bgc, r in ui:
        out.append(f"| {label} | `{fg}` | `{bgc}` | {r:.2f} |")
    out += ["", f"Caret `{P.CARET}` on the editor background: {caret:.2f}:1 (non-text graphic, needs 3:1).", ""]
    pr = parent_report()
    out += ["## Language keys inherited from the IDE's Default scheme", "",
            f"The scheme's parent is the IDE's Default scheme, whose colors are tuned for white. `tools/audit_parent.py` lists every",
            f"attribute that Default colors explicitly (IntelliJ IDEA 2026.3 with bundled plugins); {len(pr)} of them are re-colored",
            f"with palette tokens. Lowest contrast among them: {min(r[2] for r in pr):.2f}:1.", "",
            "| Key | Color | Checked against | Worst ratio |", "| --- | --- | --- | --- |"]
    for k, fg, r, against in pr:
        out.append(f"| {k} | `{fg}` | {against if against == 'editor' else '`' + against + '`'} | {r:.2f} |")
    out.append("")
    write("CONTRAST.md", "\n".join(out))
    return bad


if __name__ == "__main__":
    bad = build_contrast_md() + sum(r[2] < 4.5 for r in parent_report())
    if bad:
        sys.exit(f"contrast check failed ({bad})")
    print("jar:", build_jetbrains())
    print("vim:", build_vim())
    print("CONTRAST.md ok")
