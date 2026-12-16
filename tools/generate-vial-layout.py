#!/usr/bin/env python3
"""Regenerate the Vial definition from the shield's matrix transform and layout."""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SHIELD = ROOT / "config/boards/shields/charybdis"


def generate(module):
    matrix = (SHIELD / "charybdis.dtsi").read_text()
    physical = (SHIELD / "charybdis-layouts.dtsi").read_text()
    positions = [tuple(map(int, coord)) for coord in re.findall(r"RC\((\d+),(\d+)\)", matrix)]
    geometry = [
        tuple(map(int, coords.split()))
        for coords in re.findall(r"<&key_physical_attrs\s+([\d\s]+)>", physical)
    ]
    if len(positions) != len(geometry) or len(set(positions)) != len(positions):
        raise ValueError("Matrix and physical layout must define the same unique key positions")

    rows = {}
    for (row, column), (width, height, x, y, rotation, _, _) in zip(positions, geometry):
        if (width, height, rotation) != (100, 100, 0):
            raise ValueError("This layout generator expects unrotated 1u keys")
        rows.setdefault(y, []).append((x, f"{row},{column}"))

    keymap = []
    previous_y = -100
    for y, keys in sorted(rows.items()):
        line = []
        cursor = 0
        for i, (x, key) in enumerate(sorted(keys)):
            offset = {}
            if x != cursor:
                offset["x"] = (x - cursor) / 100
            if i == 0 and y - previous_y != 100:
                offset["y"] = (y - previous_y - 100) / 100
            if offset:
                line.append(offset)
            line.append(key)
            cursor = x + 100
        keymap.append(line)
        previous_y = y

    vial = {
        "name": "Charybdis 4x6",
        "matrix": {
            "rows": int(re.search(r"rows\s*=\s*<(\d+)>", matrix)[1]),
            "cols": int(re.search(r"columns\s*=\s*<(\d+)>", matrix)[1]),
        },
        "layouts": {"keymap": keymap},
    }
    board = {"layouts": {"LAYOUT": {"layout": [{"matrix": p} for p in positions]}}}
    with TemporaryDirectory() as temp:
        inputs = Path(temp) / "charybdis"
        inputs.mkdir()
        (inputs / "vial.json").write_text(json.dumps(vial))
        (inputs / "keyboard.json").write_text(json.dumps(board))
        subprocess.run([
            sys.executable, str(module / "scripts/generate_ft_vial_keyboard.py"),
            "charybdis", str(inputs / "vial.json"), str(inputs / "keyboard.json"),
            "LAYOUT", "none", "--trackball", "--out", str(ROOT / "config/ft_vial"),
        ], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zmk_vial", type=Path, help="Path to the zmk-vial checkout")
    generate(parser.parse_args().zmk_vial.resolve())
