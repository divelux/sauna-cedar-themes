#!/usr/bin/env python3
"""Audit keys inherited from the parent "Default" scheme of IntelliJ-based IDEs.

Our scheme has parent_scheme="Default": any attribute that Default defines with an explicit
FOREGROUND and that we do not override keeps Default's color, tuned for a white background.
This script reads Default from the IDE's DefaultColorSchemesManager.xml plus the plugins'
*Default.xml additional schemes and writes tools/parent_keys.json: every such key with the
palette token we map it to. build.py overrides all of them.

  python3 tools/audit_parent.py DefaultColorSchemesManager.xml schemes.json
"""
import json, os, re, sys, xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import palette as P  # noqa

RULES = [
    (r"DOC_COMMENT|DOC_TAG|JAVADOC|DOC_MARKUP|KDOC", "docComment"),
    (r"COMMENT", "comment"),
    (r"ERROR|INVALID|BAD_|WRONG|UNRESOLVED", "error"),
    (r"WARNING|DEPRECATED", "warning"),
    (r"ANNOTATION|METADATA|DECORATOR|PREPROCESSOR|MACRO|DIRECTIVE|PRAGMA|ATTRIBUTE_SELECTOR", "warning"),
    (r"STRING|CHAR|TEXT_BLOCK|REGEXP|PATTERN|QUOTE|CODE_SPAN|CODE_BLOCK|BACKTICK|LITERAL", "string"),
    (r"NUMBER|NUMERIC|INTEGER|FLOAT|COLOR_LITERAL|UNIT", "number"),
    (r"CONSTANT|ENUM_CONST|BOOLEAN|NULL|PREDEFINED|BUILTIN_CONSTANT", "constant"),
    (r"KEYWORD|RESERVED|MODIFIER|BUILTIN|BUILT_IN|SELF|THIS|LABEL|HEADER|HEADING|TITLE|BOLD", "keyword"),
    (r"TAG", "tag"),
    (r"URL|LINK|HYPERLINK|IMAGE|REFERENCE_LINK", "function"),
    (r"FUNCTION|METHOD|CALL|CONSTRUCTOR|SELECTOR|PSEUDO|COMMAND|RULE", "function"),
    (r"CLASS|TYPE|INTERFACE|ENUM|TRAIT|STRUCT|OBJECT|NAMESPACE|PACKAGE|MODULE|GENERIC|TYPEDEF|SCHEMA|TABLE|COLUMN|DATABASE", "type"),
    (r"PARAMETER|PARAM|ARGUMENT|ATTRIBUTE|ATTR|PROPERTY_NAME|KEY|NAMED_ARG", "attribute"),
    (r"FIELD|MEMBER_VARIABLE|INSTANCE_VARIABLE|PROPERTY|GLOBAL|STATIC|ENTITY", "number"),
    (r"OPERATOR|OPERATION|SIGN|BRACE|BRACKET|PAREN|COMMA|SEMICOLON|DOT|PUNCT|DELIM|SEPARATOR|ARROW|COLON|ESCAPE", "operator"),
    (r"VARIABLE|LOCAL|IDENTIFIER|NAME|VALUE|TEXT|OUTPUT|INPUT", "text"),
]


def collect(root):
    """key -> dict(FOREGROUND/BACKGROUND/FONT_TYPE) for attributes with explicit values."""
    out = {}
    attrs = root.find("attributes") if root.tag == "scheme" else root
    if attrs is None:
        return out
    for o in attrs.findall("option"):
        v = o.find("value")
        if v is None:
            continue
        d = {x.get("name"): x.get("value") for x in v.findall("option")}
        out[o.get("name")] = d
    return out


def main(dcsm, schemes_json):
    keys = {}
    root = ET.parse(dcsm).getroot()
    for s in root.iter("scheme"):
        if s.get("name") == "Default":
            keys.update(collect(s))
    extra = json.load(open(schemes_json))
    for path, text in extra.items():
        base = os.path.basename(path)
        if not re.search(r"Default\.xml$", base) or "Darcula" in base:
            continue
        try:
            r = ET.fromstring(text)
        except ET.ParseError:
            continue
        if r.tag != "scheme":
            r = r if r.find("option") is not None else r
        for k, d in collect(r).items():
            keys.setdefault(k, d)
    res = {}
    for k, d in sorted(keys.items()):
        fg = d.get("FOREGROUND")
        if not fg:
            continue
        fg = "#" + fg.rjust(6, "0")[-6:]
        tok = None
        for rx, t in RULES:
            if re.search(rx, k.upper()):
                tok = t
                break
        worst = min(P.ratio(fg, s) for s in (P.BG, P.CURLINE, P.SELECTION))
        res[k] = {"default_fg": fg, "contrast_default_on_ours": round(worst, 2), "token": tok,
                  "other": {n: v for n, v in d.items() if n != "FOREGROUND"}}
    json.dump(res, open(os.path.join(HERE, "parent_keys.json"), "w"), indent=1, sort_keys=True)
    low = [k for k, v in res.items() if v["contrast_default_on_ours"] < 4.5]
    print(f"{len(res)} inherited keys with explicit foreground, {len(low)} would be below 4.5:1 without override")


if __name__ == "__main__":
    main(*sys.argv[1:3])
