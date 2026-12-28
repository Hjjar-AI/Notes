#!/usr/bin/env python3
"""Validate and compile the MIYAAR Figma token extract without network access.

Usage:
    python3 scripts/build_tokens.py --check
    python3 scripts/build_tokens.py --css-output /tmp/miyaar.css \
        --json-output /tmp/miyaar-resolved.json

The default output paths regenerate assets/miyaar-tokens.css and
references/tokens-resolved.json. Use --check for a read-only validation, or
choose temporary output paths when testing changes. The input extract is never
modified.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
THEMES = ("Light", "Dark")
DEVICES = ("Desktop", "Tablet", "Mobile")
HEX_COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")
RGBA_COLOR = re.compile(
    r"^rgba\(\s*\d{1,3}\s*,\s*\d{1,3}\s*,\s*\d{1,3}\s*,\s*"
    r"(?:0|1|0?\.\d+)\s*\)$"
)


class BuildError(Exception):
    """An input or token-graph error that should stop generation."""


def read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise BuildError("cannot read {}: {}".format(path, error))


def slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def number(value: Any) -> str:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise BuildError("expected a numeric value, got {!r}".format(value))
    if not math.isfinite(value):
        raise BuildError("non-finite numeric value")
    return format(value, ".15g")


def color_value(raw: Dict[str, Any]) -> str:
    channels = []
    for key in ("r", "g", "b"):
        value = raw.get(key)
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise BuildError("color channel {} is not numeric".format(key))
        if not math.isfinite(value) or not 0 <= value <= 1:
            raise BuildError("color channel {} is outside 0..1".format(key))
        channels.append(int(round(value * 255)))
    alpha = raw.get("a", 1)
    if isinstance(alpha, bool) or not isinstance(alpha, (int, float)):
        raise BuildError("color alpha is not numeric")
    if not math.isfinite(alpha) or not 0 <= alpha <= 1:
        raise BuildError("color alpha is outside 0..1")
    if alpha >= 1:
        return "#" + "".join("{:02x}".format(channel) for channel in channels)
    return "rgba({}, {}, {}, {})".format(
        channels[0], channels[1], channels[2], format(alpha, ".4g")
    )


class Compiler:
    def __init__(
        self,
        variables: List[Dict[str, Any]],
        collections: List[Dict[str, Any]],
        prefix: str,
        primitive_mode: str,
    ) -> None:
        self.variables = variables
        self.collection_by_id = {collection["id"]: collection for collection in collections}
        self.variable_by_id = {variable["id"]: variable for variable in variables}
        if len(self.variable_by_id) != len(variables):
            raise BuildError("duplicate Figma variable IDs")
        if len(self.collection_by_id) != len(collections):
            raise BuildError("duplicate Figma collection IDs")
        self.prefix = slug(prefix)
        if not self.prefix:
            raise BuildError("CSS prefix is empty")
        self.primitive_mode = primitive_mode
        self.names: Dict[str, str] = {}
        for variable in variables:
            if variable.get("c") not in self.collection_by_id:
                raise BuildError("unknown collection for {}".format(variable.get("n")))
            name = self.css_name(variable)
            if name in self.names:
                raise BuildError("CSS name collision: {} and {}".format(self.names[name], name))
            self.names[variable["id"]] = name

    def css_name(self, variable: Dict[str, Any]) -> str:
        collection = self.collection_by_id[variable["c"]]
        collection_slug = slug(collection.get("name", ""))
        token_slug = slug(variable.get("n", ""))
        if not collection_slug or not token_slug:
            raise BuildError("empty collection or token name")
        return "--{}-{}-{}".format(self.prefix, collection_slug, token_slug)

    def mode_for(
        self, collection: Dict[str, Any], theme: str, device: str
    ) -> str:
        modes = collection.get("modes") or []
        names = [mode.get("name") for mode in modes]
        collection_name = collection.get("name")
        if collection_name == "Semantic":
            wanted = theme
        elif collection_name == "Typography":
            wanted = device
        elif collection_name == "Primitives":
            wanted = self.primitive_mode
        else:
            default_id = collection.get("defaultModeId")
            if default_id in [mode.get("modeId") for mode in modes]:
                return default_id
            wanted = names[0] if names else None
        for mode in modes:
            if mode.get("name") == wanted:
                return mode["modeId"]
        raise BuildError(
            "collection {} has no mode {!r}".format(collection_name, wanted)
        )

    def resolve(
        self,
        variable: Dict[str, Any],
        theme: str,
        device: str,
        trail: Tuple[str, ...] = (),
    ) -> Any:
        variable_id = variable["id"]
        if variable_id in trail:
            raise BuildError("cyclic alias involving {}".format(variable.get("n")))
        collection = self.collection_by_id[variable["c"]]
        mode = self.mode_for(collection, theme, device)
        values = variable.get("v") or {}
        if mode not in values:
            raise BuildError(
                "{} has no value for mode {} ({})".format(
                    variable.get("n"), mode, collection.get("name")
                )
            )
        raw = values[mode]
        if isinstance(raw, dict) and raw.get("type") == "VARIABLE_ALIAS":
            target_id = raw.get("id")
            if target_id not in self.variable_by_id:
                raise BuildError(
                    "{} aliases missing variable {}".format(variable.get("n"), target_id)
                )
            return self.resolve(
                self.variable_by_id[target_id], theme, device, trail + (variable_id,)
            )
        if isinstance(raw, dict) and "r" in raw:
            return color_value(raw)
        if raw is None or isinstance(raw, (dict, list)):
            raise BuildError("unsupported value for {}".format(variable.get("n")))
        return raw

    def css_value(self, variable: Dict[str, Any], value: Any) -> str:
        kind = variable.get("t")
        if kind == "COLOR":
            if not isinstance(value, str) or not (
                HEX_COLOR.fullmatch(value) or RGBA_COLOR.fullmatch(value)
            ):
                raise BuildError("invalid resolved color for {}".format(variable.get("n")))
            return value
        if kind == "FLOAT":
            return number(value) + "px"
        if kind == "STRING":
            if "Font Weight" in variable.get("n", ""):
                weights = {"Regular": "400", "Medium": "500", "Bold": "700"}
                if value in weights:
                    return weights[value]
                if str(value) in {"100", "200", "300", "400", "500", "600", "700", "800", "900"}:
                    return str(value)
            return json.dumps(str(value), ensure_ascii=False)
        raise BuildError("unsupported token type {!r}".format(kind))

    def resolved(self) -> Dict[str, Dict[str, str]]:
        result: Dict[str, Dict[str, str]] = {}
        for theme in THEMES:
            for device in DEVICES:
                context: Dict[str, str] = {}
                for variable in self.variables:
                    value = self.resolve(variable, theme, device)
                    context[self.names[variable["id"]]] = self.css_value(variable, value)
                result["{}-{}".format(theme.lower(), device.lower())] = context
        return result

    def font_variable(self) -> str:
        for variable in self.variables:
            if variable.get("n") == "Typography/Raw Font Family/font-family":
                return self.names[variable["id"]]
        return ""


def block(selector: str, values: Dict[str, str], base: Dict[str, str] = None) -> str:
    names = [
        name for name, value in values.items()
        if base is None or value != base.get(name)
    ]
    if not names:
        return ""
    return selector + " {\n" + "\n".join(
        "  {}: {};".format(name, values[name]) for name in names
    ) + "\n}\n"


def parse_args(argv: List[str] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=PACKAGE_ROOT / "references/tokens.json")
    parser.add_argument("--styles", type=Path, default=PACKAGE_ROOT / "references/styles.json")
    parser.add_argument("--css-output", type=Path, default=PACKAGE_ROOT / "assets/miyaar-tokens.css")
    parser.add_argument("--json-output", type=Path, default=PACKAGE_ROOT / "references/tokens-resolved.json")
    parser.add_argument("--prefix", default="miyaar", help="CSS custom-property prefix")
    parser.add_argument("--primitive-mode", default="Qomra", help="primitive color mode; IBM Arabic is not a silent correction")
    parser.add_argument("--tablet-width", type=int, default=1023, help="implementation tablet breakpoint in px")
    parser.add_argument("--mobile-width", type=int, default=639, help="implementation mobile breakpoint in px")
    parser.add_argument("--expect-count", type=int, help="optional expected raw variable count")
    parser.add_argument("--check", action="store_true", help="validate without writing output files")
    args = parser.parse_args(argv)
    if args.tablet_width <= 0 or args.mobile_width <= 0:
        parser.error("breakpoint widths must be positive")
    if args.check and (args.css_output != PACKAGE_ROOT / "assets/miyaar-tokens.css" or args.json_output != PACKAGE_ROOT / "references/tokens-resolved.json"):
        parser.error("--check cannot be combined with output paths")
    return args


def main(argv: List[str] = None) -> int:
    args = parse_args(argv)
    try:
        token_data = read_json(args.input)
        style_data = read_json(args.styles)
        variables = token_data.get("variables")
        collections = style_data.get("collections")
        if not isinstance(variables, list) or not isinstance(collections, list):
            raise BuildError("tokens.json and styles.json have an unexpected schema")
        if args.expect_count is not None and len(variables) != args.expect_count:
            raise BuildError("expected {} variables, found {}".format(args.expect_count, len(variables)))
        compiler = Compiler(variables, collections, args.prefix, args.primitive_mode)
        resolved = compiler.resolved()

        css = (
            "/* MIYAAR by obeida amin. Extracted 2026-10-18. "
            "See references/source.md. Generated by scripts/build_tokens.py. */\n"
        )
        css += block(":root", resolved["light-desktop"])
        css += block('[data-theme="dark"]', resolved["dark-desktop"], resolved["light-desktop"])
        font_variable = compiler.font_variable()
        if font_variable:
            css += '[data-font="ibm"] {{ {}: "IBM Plex Sans Arabic"; }}\n'.format(font_variable)
        css += "/* Breakpoints are implementation defaults, not extracted Figma values. */\n"
        for width, device in ((args.tablet_width, "Tablet"), (args.mobile_width, "Mobile")):
            for theme in THEMES:
                key = "{}-{}".format(theme.lower(), device.lower())
                base_key = "{}-desktop".format(theme.lower())
                selector = ":root" if theme == "Light" else '[data-theme="dark"]'
                content = block(selector, resolved[key], resolved[base_key])
                if content:
                    css += "@media (max-width: {}px) {{\n{}}}\n".format(width, content)

        if not args.check:
            protected = {args.input.resolve(), args.styles.resolve()}
            if args.css_output.resolve() in protected or args.json_output.resolve() in protected:
                raise BuildError("output paths must not overwrite the input extract")
            for output, content in ((args.css_output, css), (args.json_output, json.dumps(resolved, ensure_ascii=False, indent=2) + "\n")):
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_text(content, encoding="utf-8")
        print(
            "Validated {} tokens across {} theme/device combinations; {}.".format(
                len(variables), len(resolved), "no files written" if args.check else "outputs written"
            )
        )
        return 0
    except (BuildError, OSError) as error:
        print("error: {}".format(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
