"""Names shared by the scanner and the generator for what a component becomes in a page object."""

from __future__ import annotations

import re


def plural(name: str) -> str:
    """'inventory_item' -> 'inventory_items', 'entry' -> 'entries', 'box' -> 'boxes'."""
    if re.search(r"[^aeiou]y$", name):
        return name[:-1] + "ies"
    if re.search(r"(s|x|z|ch|sh)$", name):
        return name + "es"
    return name + "s"


def component_class_name(name: str) -> str:
    """'inventory_item' -> 'InventoryItem'."""
    return "".join(part.capitalize() for part in name.split("_"))


def component_members(name: str) -> set[str]:
    """Page-object members generated for a component (see page.py.j2), so flat locator names avoid them."""
    return {name, plural(name), f"{name}_list"}
