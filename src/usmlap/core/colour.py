"""This module defines hex colours."""

import re
from typing import Any, Self

import seaborn as sns
from pydantic import GetCoreSchemaHandler
from pydantic_core import CoreSchema, core_schema

REGEXP = "^#[0-9A-Fa-f]{6}$"


class HexColour(str):
    """A hex colour string."""

    def __new__(cls, value: Any) -> Self:
        value = str(value)
        if not re.fullmatch(REGEXP, value):
            raise ValueError(f"Invalid colour '{value}'; must match '{REGEXP}'")
        return super().__new__(cls, value)

    @classmethod
    def __get_pydantic_core_schema__(
        cls,
        source_type: Any,  # noqa:  S6542
        handler: GetCoreSchemaHandler,
    ) -> CoreSchema:
        return core_schema.no_info_after_validator_function(
            cls, core_schema.str_schema()
        )


def rgb_to_hex(r: float, g: float, b: float) -> HexColour:
    """Convert an rbg colour into a hex colour."""
    return HexColour(f"#{_float_to_hex(r)}{_float_to_hex(g)}{_float_to_hex(b)}")


def _float_to_hex(x: float) -> str:
    return f"{round(x * 255):02x}"


_N_COLOUR_LISTS: dict[int, list[str]] = {
    1: ["#003366"],
    2: ["#003366", "#FF6454"],
    3: ["#003366", "#F5E075", "#FF6454"],
    4: ["#003366", "#69C2CD", "#F5E075", "#FF6454"],
    5: ["#003366", "#69C2CD", "#F5E075", "#FD9055", "#FF6454"],
}


def get_n_colours(n: int) -> set[HexColour]:
    """Get a list of ``n`` colours.

    The maximum value of ``n`` is given by ``N_COLOUR_MAX``.
    """
    if n in _N_COLOUR_LISTS:
        return {HexColour(colour) for colour in _N_COLOUR_LISTS[n]}
    return {rgb_to_hex(r, g, b) for r, g, b in sns.color_palette(n_colors=n)}
