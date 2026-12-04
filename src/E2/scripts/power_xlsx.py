from __future__ import annotations

import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def col_index(ref: str) -> int:
    letters = "".join(ch for ch in ref if ch.isalpha())
    value = 0
    for ch in letters:
        value = value * 26 + (ord(ch.upper()) - ord("A") + 1)
    return value - 1


def read_power_xlsx(path: Path) -> list[tuple[float, float, str]]:
    with zipfile.ZipFile(path) as archive:
        sheet = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
    rows: list[tuple[float, float, str]] = []
    for row in sheet.findall(".//m:row", NS):
        values: dict[int, str] = {}
        for cell in row.findall("m:c", NS):
            index = col_index(cell.attrib["r"])
            kind = cell.attrib.get("t")
            if kind == "inlineStr":
                node = cell.find("m:is/m:t", NS)
                values[index] = node.text if node is not None else ""
            else:
                node = cell.find("m:v", NS)
                values[index] = node.text if node is not None else ""
        if 0 not in values or 1 not in values:
            continue
        try:
            wavelength = float(values[0])
            power = float(values[1])
        except ValueError:
            continue
        rows.append((wavelength, power, values.get(2, "")))
    return rows
