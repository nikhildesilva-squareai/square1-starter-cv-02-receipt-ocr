"""
Reading + reconciliation: match price cells against the provided fixed-font
glyph templates, parse the numbers, and check that the receipt adds up.

The font is FIXED, so deterministic template matching reads the digits — no
model, no internet. The glyph templates ship in `dataset/glyphs/`.
Tests define the contract.
"""
from __future__ import annotations

import csv
import json
import os

import numpy as np
from PIL import Image


def load_glyphs(glyph_dir: str) -> dict[str, np.ndarray]:
    """Load the provided glyph templates into {char: 2D uint8 array}.

    TODO: read 0.png..9.png plus dot.png ('.') and dollar.png ('$') from
    `glyph_dir` and return them keyed by the character they represent.
    """
    raise NotImplementedError("Implement load_glyphs")


def read_price(strip: np.ndarray, glyphs: dict[str, np.ndarray]) -> str:
    """Read a right-aligned price string (e.g. '$12.50') from an image strip.

    TODO: prices sit on a fixed-width grid that always begins with '$'. Walk
    the fixed-width cells, match each against the nearest glyph template (e.g.
    lowest sum-of-squared-error), and assemble the string.
    """
    raise NotImplementedError("Implement read_price")


def load_labels(csv_path: str) -> list[dict]:
    """Load labels.csv. Parse the `items` column (JSON) into a list of dicts.

    Return one dict per row with keys: image, items (list), subtotal, tax, total.
    """
    raise NotImplementedError("Implement load_labels")


def reconcile(items: list[dict], subtotal: float, tax: float, total: float,
              tol: float = 0.01) -> bool:
    """Return True iff the receipt's numbers add up.

    TODO: check that sum(item prices) == subtotal AND
    round(subtotal + tax, 2) == total, each within `tol`.
    """
    raise NotImplementedError("Implement reconcile")
