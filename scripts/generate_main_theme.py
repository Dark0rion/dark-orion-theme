"""Generate the main "Dark Orion" VS Code theme from a palette profile.

The workbench (UI) colors come from scripts/templates/workbench-template.json (a near-black
base), with its neutral grays and accents remapped for the chosen profile. The token colors follow the
role structure of familiar editor themes (control flow, keywords, types, variables, constants,
strings, numbers), using Dark Orion's own hues.

Usage:
    python3 scripts/generate_main_theme.py             # profile "c" (darker hybrid)
    python3 scripts/generate_main_theme.py --profile b # profile "b" (lighter background)

Output:
    ports/vscode/themes/dark-orion-color-theme.json
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEMES = ROOT / "ports/vscode/themes"
TEMPLATE = ROOT / "scripts/templates/workbench-template.json"
OUTPUT = THEMES / "dark-orion-color-theme.json"

# Accents of the template (blue primary, amber) remapped to the brightened set.
ACCENTS = {
    "6b93f8": "7aa2ff", "9db8ff": "a8c0ff", "bcd0ff": "c6d6ff", "cbd5e1": "d3dbe8",
    "86efac": "8ff0b0", "fb7185": "ff7b8f", "c4b5fd": "cdbfff", "67e8f9": "70ecfb",
}

PROFILES = {
    "c": {
        "neutrals": {
            "0a0a0a": "151517", "0d0d0d": "18181b", "121212": "1b1b1f", "141414": "1f1f23",
            "171717": "222226", "1f1f1f": "2a2a2e", "262626": "323237", "2a2a2a": "37373c",
            "3a3a3a": "46464c", "404040": "4c4c52", "525252": "5e5e66", "5c5c5c": "6a6a72",
            "737373": "80808a", "7a7a7a": "8a8a92", "a3a3a3": "a8a8ae", "e5e5e5": "e0e0e4",
            "fafafa": "f4f4f6",
        },
        "tokens": {
            "control": "#c8a8f0", "keyword": "#7aa2ff", "string": "#e0a98a", "number": "#b5d3a0",
            "function": "#e3b556", "type": "#5fd0be", "variable": "#a8c8ff", "constant": "#6cc3f5",
            "comment": "#8a8a92", "regex": "#d98b8b", "escape": "#e6c07a", "punct": "#a8a8ae",
        },
    },
    "b": {
        "neutrals": {
            "0a0a0a": "1c1c1f", "0d0d0d": "1f1f23", "121212": "232327", "141414": "26262b",
            "171717": "29292e", "1f1f1f": "313136", "262626": "38383e", "2a2a2a": "3c3c42",
            "3a3a3a": "4a4a51", "404040": "505057", "525252": "606068", "5c5c5c": "6c6c75",
            "737373": "84848d", "7a7a7a": "8a8a93", "a3a3a3": "aeaeb4", "e5e5e5": "d8d8dc",
            "fafafa": "f4f4f6",
        },
        "tokens": {
            "control": "#c8a8f0", "keyword": "#7aa2ff", "string": "#e0a98a", "number": "#b5d3a0",
            "function": "#e3b556", "type": "#5fd0be", "variable": "#a8c8ff", "constant": "#6cc3f5",
            "comment": "#7b9a72", "regex": "#d98b8b", "escape": "#e6c07a", "punct": "#aeaeb4",
        },
    },
}


def remap(text, mapping):
    """Replace exact 6-digit hex colors (keeping any alpha suffix)."""
    def sub(match):
        value = match.group(1).lower()
        return "#" + mapping.get(value, value) + (match.group(2) or "")
    return re.sub(r"#([0-9a-fA-F]{6})([0-9a-fA-F]{2})?(?![0-9a-fA-F])", sub, text)


def rule(name, scopes, color, style=None):
    settings = {"foreground": color}
    if style:
        settings["fontStyle"] = style
    return {"name": name, "scope": scopes, "settings": settings}


def token_colors(c):
    return [
        rule("Comments", ["comment", "punctuation.definition.comment"], c["comment"], "italic"),
        rule("Control flow", [
            "keyword.control", "keyword.control.flow", "keyword.control.import",
            "keyword.control.export", "keyword.control.from", "keyword.control.default",
            "keyword.control.loop", "keyword.control.conditional", "keyword.control.trycatch",
            "keyword.control.as", "keyword.control.switch", "keyword.control.return",
            "keyword.control.flow.return", "keyword.control.yield", "keyword.control.await",
        ], c["control"]),
        rule("Keywords and storage", [
            "keyword", "storage", "storage.type", "storage.modifier", "keyword.other",
            "keyword.operator.new", "keyword.operator.expression", "keyword.operator.word",
            "keyword.operator.typeof", "keyword.operator.instanceof", "keyword.operator.delete",
            "keyword.type", "constant.language", "variable.language", "variable.language.this",
            "variable.language.super", "storage.type.function.arrow",
        ], c["keyword"]),
        rule("Operators and punctuation", [
            "keyword.operator", "keyword.operator.assignment", "keyword.operator.arithmetic",
            "keyword.operator.logical", "keyword.operator.comparison", "punctuation",
            "meta.brace", "punctuation.separator", "punctuation.terminator",
        ], c["punct"]),
        rule("Variables", ["variable", "variable.other", "variable.other.readwrite",
                           "meta.definition.variable", "variable.parameter", "meta.parameters"], c["variable"]),
        rule("Properties and object keys", [
            "variable.other.property", "variable.other.object.property", "meta.object-literal.key",
            "support.type.property-name", "variable.object.property",
        ], c["variable"]),
        rule("Constants and enum members", [
            "variable.other.constant", "variable.other.enummember", "constant.other",
            "variable.other.readonly", "constant.other.enum", "support.constant",
        ], c["constant"]),
        rule("Functions and methods", [
            "entity.name.function", "support.function", "meta.function-call entity.name.function",
            "variable.function", "support.function.builtin",
        ], c["function"]),
        rule("Decorators and attributes", [
            "meta.decorator", "entity.name.function.decorator", "punctuation.decorator",
            "storage.type.annotation", "entity.name.type.attribute",
        ], c["function"]),
        rule("Classes, types and namespaces", [
            "entity.name.type", "entity.name.class", "entity.other.inherited-class", "support.class",
            "support.type", "storage.type.class", "entity.name.namespace", "entity.name.module",
            "support.module", "support.type.primitive", "support.type.builtin",
        ], c["type"]),
        rule("Strings", ["string", "string.quoted", "string.template"], c["string"]),
        rule("Template expression delimiters", [
            "punctuation.definition.template-expression", "punctuation.section.embedded",
        ], c["keyword"]),
        rule("Numbers", ["constant.numeric", "keyword.other.unit"], c["number"]),
        rule("Regex", ["string.regexp", "constant.other.character-class.regexp"], c["regex"]),
        rule("Escape sequences", ["constant.character.escape"], c["escape"]),
        rule("HTML and JSX tags", ["entity.name.tag", "support.class.component"], c["keyword"]),
        rule("Tag punctuation", ["punctuation.definition.tag"], "#808089"),
        rule("HTML attributes", ["entity.other.attribute-name"], c["variable"]),
        rule("CSS selectors", [
            "entity.other.attribute-name.class.css", "entity.other.attribute-name.id.css",
            "entity.name.tag.css", "entity.other.attribute-name.pseudo-class.css",
        ], c["function"]),
        rule("CSS properties", ["support.type.property-name.css", "meta.property-name.css"], c["variable"]),
        rule("CSS values", ["support.constant.property-value.css", "constant.other.color"], c["string"]),
        rule("JSON keys", ["support.type.property-name.json"], c["variable"]),
        rule("SQL keywords", ["keyword.other.DML.sql", "keyword.other.DDL.sql",
                              "keyword.other.create.sql", "support.function.aggregate.sql"], c["keyword"]),
        rule("Markdown headings", ["markup.heading", "entity.name.section.markdown",
                                   "punctuation.definition.heading.markdown"], c["keyword"], "bold"),
        rule("Markdown bold", ["markup.bold"], c["keyword"], "bold"),
        rule("Markdown italic", ["markup.italic"], c["variable"], "italic"),
        rule("Markdown code", ["markup.inline.raw", "markup.fenced_code.block", "markup.raw"], c["string"]),
        rule("Markdown links", ["markup.underline.link", "string.other.link"], c["keyword"]),
        rule("Markdown quotes", ["markup.quote"], c["comment"], "italic"),
        rule("Markdown list markers", ["punctuation.definition.list.begin.markdown",
                                       "beginning.punctuation.definition.list.markdown"], c["control"]),
        rule("Diff inserted", ["markup.inserted"], c["number"]),
        rule("Diff deleted", ["markup.deleted"], "#e07a7a"),
        rule("Diff changed", ["markup.changed"], c["function"]),
        rule("Invalid", ["invalid", "invalid.illegal"], "#e07a7a", "underline"),
        rule("Deprecated", ["invalid.deprecated"], c["punct"], "strikethrough"),
    ]


def semantic_colors(c):
    return {
        "variable": c["variable"], "variable.readonly": c["constant"], "parameter": c["variable"],
        "property": c["variable"], "property.readonly": c["constant"],
        "function": c["function"], "method": c["function"],
        "class": c["type"], "interface": c["type"], "enum": c["type"], "struct": c["type"],
        "type": c["type"], "typeParameter": c["type"], "namespace": c["type"],
        "enumMember": c["constant"], "decorator": c["function"], "keyword": c["keyword"],
        "comment": {"foreground": c["comment"], "italic": True},
        "*.deprecated": {"strikethrough": True},
    }


def main():
    parser = argparse.ArgumentParser(description="Generate the main Dark Orion theme.")
    parser.add_argument("--profile", choices=sorted(PROFILES), default="c")
    profile = PROFILES[parser.parse_args().profile]

    mapping = {**profile["neutrals"], **ACCENTS}
    theme = json.loads(remap(TEMPLATE.read_text(encoding="utf-8"), mapping))
    theme["name"] = "Dark Orion"
    theme["tokenColors"] = token_colors(profile["tokens"])
    theme["semanticTokenColors"] = semantic_colors(profile["tokens"])
    OUTPUT.write_text(json.dumps(theme, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote", OUTPUT.relative_to(ROOT), "| editor.background", theme["colors"]["editor.background"])


if __name__ == "__main__":
    main()
