# Sauna Cedar contrast table

WCAG 2.x contrast ratios, computed by `tools/palette.py` (relative luminance, sRGB).
AA for normal text needs 4.5:1. Every row below passes.

Editor background `#f6ead8`, caret row `#efdfc6`, selection `#f5d7bb`, gutter `#f0e2cc`.
256-color (Vim without true color): background 230, cursor line 224, selection 223.

| Token | Color | on background | on caret row | on selection | on gutter | 256 index | 256 worst |
| --- | --- | --- | --- | --- | --- | --- | --- |
| text | `#2b1d12` | 13.73 | 12.46 | 11.90 | 12.78 | 52 | 10.49 |
| comment | `#65503b` | 6.40 | 5.80 | 5.54 | 5.95 | 240 | 5.28 |
| keyword | `#9a3a10` | 5.92 | 5.37 | 5.13 | 5.51 | 88 | 7.68 |
| string | `#3a5c1d` | 6.48 | 5.88 | 5.61 | 6.03 | 22 | 5.91 |
| number | `#8a2f5c` | 6.69 | 6.07 | 5.80 | 6.23 | 89 | 7.10 |
| constant | `#8a2f5c` | 6.69 | 6.07 | 5.80 | 6.23 | 89 | 7.10 |
| function | `#1d5470` | 6.92 | 6.28 | 6.00 | 6.44 | 24 | 5.22 |
| type | `#7a4a0c` | 6.29 | 5.70 | 5.45 | 5.85 | 58 | 4.99 |
| tag | `#9a3a10` | 5.92 | 5.37 | 5.13 | 5.51 | 88 | 7.68 |
| attribute | `#6a4a1c` | 6.78 | 6.15 | 5.87 | 6.31 | 58 | 4.99 |
| operator | `#4a3423` | 9.79 | 8.88 | 8.48 | 9.11 | 58 | 4.99 |
| docComment | `#5e5a2a` | 5.95 | 5.40 | 5.16 | 5.54 | 58 | 4.99 |
| linenr | `#6e5844` | 5.63 | 5.10 | 4.88 | 5.24 | 240 | 5.28 |
| error | `#a21d17` | 6.49 | 5.89 | 5.62 | 6.04 | 124 | 5.52 |
| warning | `#7a4f00` | 6.00 | 5.45 | 5.20 | 5.59 | 58 | 4.99 |
| info | `#1d5470` | 6.92 | 6.28 | 6.00 | 6.44 | 24 | 5.22 |

## Interface pairs (JetBrains theme, Vim UI)

| Pair | Foreground | Background | Ratio |
| --- | --- | --- | --- |
| ink on cedar (tool window headers, tab strip) | `#2b1d12` | `#e6cfae` | 10.80 |
| ink on paper (panels, popups) | `#2b1d12` | `#fbf4e9` | 14.93 |
| ink on field (inputs, menus) | `#2b1d12` | `#fffaf2` | 15.70 |
| ink on ember tint (selected rows) | `#2b1d12` | `#f5d7bb` | 11.90 |
| muted text on cedar (inactive tabs, hints) | `#65503b` | `#e6cfae` | 5.03 |
| muted text on paper | `#65503b` | `#fbf4e9` | 6.95 |
| line numbers on gutter | `#6e5844` | `#f0e2cc` | 5.24 |
| ink on search match | `#2b1d12` | `#f2d58c` | 11.40 |
| white on dark ember (default button) | `#ffffff` | `#9a3a10` | 7.03 |
| links on paper | `#1d5470` | `#fbf4e9` | 7.52 |
| unused code (JetBrains) on selection | `#6e5844` | `#f5d7bb` | 4.88 |
| visited link on selection | `#6a3d7a` | `#f5d7bb` | 5.98 |
| ink on current search match (Vim IncSearch) | `#2b1d12` | `#f0b07a` | 8.70 |
| error text on error background | `#a21d17` | `#f6d6cf` | 5.67 |
| inlay hints / folded text | `#65503b` | `#ecdcc4` | 5.64 |
| terminal cyan on selection (worst ANSI color) | `#1f5f5b` | `#f5d7bb` | 5.38 |

Caret `#c2541a` on the editor background: 3.86:1 (non-text graphic, needs 3:1).

## Language keys inherited from the IDE's Default scheme

The scheme's parent is the IDE's Default scheme, whose colors are tuned for white. `tools/audit_parent.py` lists every
attribute that Default colors explicitly (IntelliJ IDEA 2026.3 with bundled plugins); 89 of them are re-colored
with palette tokens. Lowest contrast among them: 4.88:1.

| Key | Color | Checked against | Worst ratio |
| --- | --- | --- | --- |
| ANNOTATION_NAME_ATTRIBUTES | `#7a4f00` | editor | 5.20 |
| BASH.EXTERNAL_COMMAND | `#1d5470` | editor | 6.00 |
| BASH.FUNCTION_CALL | `#1d5470` | editor | 6.00 |
| BASH.FUNCTION_DEF_NAME | `#1d5470` | editor | 6.00 |
| BASH.INTERNAL_COMMAND | `#1d5470` | editor | 6.00 |
| BLOCK_TERMINAL_BLACK | `#2b1d12` | editor | 11.90 |
| BLOCK_TERMINAL_BLACK_BRIGHT | `#4a3423` | editor | 8.48 |
| BLOCK_TERMINAL_BLUE | `#1d5470` | editor | 6.00 |
| BLOCK_TERMINAL_BLUE_BRIGHT | `#16455c` | editor | 7.51 |
| BLOCK_TERMINAL_COMMAND | `#1d5470` | editor | 6.00 |
| BLOCK_TERMINAL_CYAN | `#1f5f5b` | editor | 5.38 |
| BLOCK_TERMINAL_CYAN_BRIGHT | `#184e4b` | editor | 6.87 |
| BLOCK_TERMINAL_GENERATE_COMMAND_PROMPT_TEXT | `#2b1d12` | editor | 11.90 |
| BLOCK_TERMINAL_GREEN | `#3a5c1d` | editor | 5.61 |
| BLOCK_TERMINAL_GREEN_BRIGHT | `#2f4c17` | editor | 7.07 |
| BLOCK_TERMINAL_MAGENTA | `#8a2f5c` | editor | 5.80 |
| BLOCK_TERMINAL_MAGENTA_BRIGHT | `#73264c` | editor | 7.26 |
| BLOCK_TERMINAL_RED | `#a21d17` | editor | 5.62 |
| BLOCK_TERMINAL_RED_BRIGHT | `#8a1712` | editor | 6.93 |
| BLOCK_TERMINAL_WHITE | `#65503b` | editor | 5.54 |
| BLOCK_TERMINAL_WHITE_BRIGHT | `#4a3423` | editor | 8.48 |
| BLOCK_TERMINAL_YELLOW | `#7a4f00` | editor | 5.20 |
| BLOCK_TERMINAL_YELLOW_BRIGHT | `#6b4500` | editor | 6.19 |
| COMPOSE_SERVICE_STATUS_ERROR | `#a21d17` | editor | 5.62 |
| COMPOSE_SERVICE_STATUS_NEUTRAL | `#65503b` | editor | 5.54 |
| COMPOSE_SERVICE_STATUS_SUCCESS | `#3a5c1d` | editor | 5.61 |
| CUSTOM_INVALID_STRING_ESCAPE_ATTRIBUTES | `#a21d17` | `#ffcccc` | 5.42 |
| CUSTOM_KEYWORD1_ATTRIBUTES | `#9a3a10` | editor | 5.13 |
| CUSTOM_KEYWORD2_ATTRIBUTES | `#9a3a10` | editor | 5.13 |
| CUSTOM_KEYWORD3_ATTRIBUTES | `#9a3a10` | editor | 5.13 |
| CUSTOM_KEYWORD4_ATTRIBUTES | `#9a3a10` | editor | 5.13 |
| CUSTOM_LINE_COMMENT_ATTRIBUTES | `#65503b` | editor | 5.54 |
| CUSTOM_MULTI_LINE_COMMENT_ATTRIBUTES | `#65503b` | editor | 5.54 |
| CUSTOM_NUMBER_ATTRIBUTES | `#8a2f5c` | editor | 5.80 |
| CUSTOM_STRING_ATTRIBUTES | `#3a5c1d` | editor | 5.61 |
| CUSTOM_VALID_STRING_ESCAPE_ATTRIBUTES | `#3a5c1d` | editor | 5.61 |
| DEBUGGER_INLINED_VALUES | `#65503b` | editor | 5.54 |
| DEBUGGER_INLINED_VALUES_EXECUTION_LINE | `#65503b` | editor | 5.54 |
| DEBUGGER_INLINED_VALUES_MODIFIED | `#7a4f00` | editor | 5.20 |
| DELETED_TEXT_ATTRIBUTES | `#6e5844` | `#f0f0f0` | 5.86 |
| DOC_TIPS_SHORTCUT | `#65503b` | editor | 5.54 |
| GROOVY_KEYWORD | `#9a3a10` | editor | 5.13 |
| HTTP_REQUEST_MULTIPART_BOUNDARY | `#2b1d12` | editor | 11.90 |
| HTTP_REQUEST_PARAMETER_NAME | `#6a4a1c` | editor | 5.87 |
| HTTP_REQUEST_PARAMETER_VALUE | `#6a4a1c` | editor | 5.87 |
| IMPLICIT_ANONYMOUS_CLASS_PARAMETER_ATTRIBUTES | `#7a4a0c` | editor | 5.45 |
| INLAY_BUTTON_DEFAULT | `#65503b` | editor | 5.54 |
| INLAY_BUTTON_FOCUSED | `#2b1d12` | editor | 11.90 |
| INLAY_BUTTON_HINT | `#65503b` | editor | 5.54 |
| INLAY_BUTTON_HOVERED | `#2b1d12` | editor | 11.90 |
| INLINE_PROMPT | `#1d5470` | editor | 6.00 |
| INLINE_SUGGESTION | `#6e5844` | editor | 4.88 |
| INSTANCE_FIELD_ATTRIBUTES | `#6a4a1c` | editor | 5.87 |
| IntelliJComposableCallTextAttributes | `#1d5470` | editor | 6.00 |
| JS.GLOBAL_VARIABLE | `#8a2f5c` | editor | 5.80 |
| JS.INSTANCE_MEMBER_FUNCTION | `#1d5470` | editor | 6.00 |
| JS.LOCAL_VARIABLE | `#2b1d12` | editor | 11.90 |
| JS.REGEXP | `#3a5c1d` | editor | 5.61 |
| KUBERNETES_POD_STATUS_ERROR | `#a21d17` | editor | 5.62 |
| KUBERNETES_POD_STATUS_OTHER | `#65503b` | editor | 5.54 |
| KUBERNETES_POD_STATUS_SUCCESS | `#3a5c1d` | editor | 5.61 |
| List/map to object conversion | `#7a4a0c` | editor | 5.45 |
| MARKDOWN_BLOCK_QUOTE_MARKER | `#3a5c1d` | editor | 5.61 |
| MARKDOWN_CODE_BLOCK | `#3a5c1d` | `#F4F7F9` | 7.15 |
| MARKDOWN_HEADER | `#9a3a10` | editor | 5.13 |
| MERMAID_CONSTANT | `#8a2f5c` | editor | 5.80 |
| MERMAID_DIAGRAM_NAME | `#2b1d12` | editor | 11.90 |
| MERMAID_EDGE | `#2b1d12` | editor | 11.90 |
| MERMAID_FRONTMATTER_DELIMITER | `#4a3423` | editor | 8.48 |
| MERMAID_GENERIC | `#7a4a0c` | editor | 5.45 |
| MERMAID_IDENTIFIER | `#2b1d12` | editor | 11.90 |
| MERMAID_KEYWORD | `#9a3a10` | editor | 5.13 |
| MERMAID_TITLE | `#9a3a10` | editor | 5.13 |
| RAINBOW_COLOR0 | `#8a2f5c` | editor | 5.80 |
| RAINBOW_COLOR1 | `#1d5470` | editor | 6.00 |
| RAINBOW_COLOR2 | `#7a4f00` | editor | 5.20 |
| RAINBOW_COLOR3 | `#3a5c1d` | editor | 5.61 |
| RAINBOW_COLOR4 | `#9a3a10` | editor | 5.13 |
| SASS_MIXIN | `#2b1d12` | editor | 11.90 |
| SQL_OUTER_QUERY_COLUMN | `#7a4a0c` | editor | 5.45 |
| STATIC_FIELD_ATTRIBUTES | `#6a4a1c` | editor | 5.87 |
| STATIC_FINAL_FIELD_ATTRIBUTES | `#6a4a1c` | editor | 5.87 |
| TEMPLATE_VARIABLE_ATTRIBUTES | `#6a4a1c` | editor | 5.87 |
| TODO_ATTRIBUTES | `#6a4a1c` | editor | 5.87 |
| TS.TYPE_PARAMETER | `#7a4a0c` | editor | 5.45 |
| TYPE_PARAMETER_NAME_ATTRIBUTES | `#7a4a0c` | editor | 5.45 |
| XPATH.FUNCTION | `#1d5470` | editor | 6.00 |
| XPATH.KEYWORD | `#9a3a10` | editor | 5.13 |
| XPATH.XPATH_NAME | `#2b1d12` | editor | 11.90 |
