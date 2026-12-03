"""Готовит отдельную копию пакета с одним изменением для проверки блокировки CI."""

import argparse
import shutil
from importlib.resources import files
from pathlib import Path

CHANGES = {
    "unit": ("catalog.py", '"Анна Ветрова", 640)', '"Анна Ветрова", 641)'),
    "integration": (
        "orders.py",
        "total=sum(p.subtotal for p in positions)",
        "total=sum(p.subtotal for p in positions) + 1",
    ),
    "e2e": (
        "templates/store/receipt.html",
        "{{ line.quantity }} × {{ line.unit_price }}",
        "1 × {{ line.unit_price }}",
    ),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=CHANGES)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    package = args.destination / "pereplet_store"
    shutil.copytree(files("pereplet_store"), package, ignore=shutil.ignore_patterns("__pycache__"))
    filename, expected, replacement = CHANGES[args.case]
    target = package / filename
    original = target.read_text(encoding="utf-8")
    if original.count(expected) != 1:
        raise ValueError(f"В {filename} ожидалось одно вхождение {expected!r}")
    target.write_text(original.replace(expected, replacement), encoding="utf-8")


if __name__ == "__main__":
    main()
