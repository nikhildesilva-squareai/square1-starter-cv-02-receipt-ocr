"""
Preprocessing: load a receipt, binarise ink vs paper, deskew the slight
rotation, and segment the text lines with a horizontal projection.

Keep it vectorised with numpy. You may use OpenCV / scikit-image too, but the
contract tests only need numpy + Pillow. Tests define the contract.
"""
from __future__ import annotations

import numpy as np
from PIL import Image


def load_receipt(path: str) -> np.ndarray:
    """Load a receipt PNG as a 2D grayscale numpy array (dtype uint8)."""
    raise NotImplementedError("Implement load_receipt")


def to_binary(gray: np.ndarray) -> np.ndarray:
    """Threshold the grayscale image into a binary array.

    TODO: return a 2D array where ink (dark) is True/1 and paper (light) is
    False/0. A simple or Otsu threshold is fine — the receipts are high
    contrast, but watch out for the faint-ink ones.
    """
    raise NotImplementedError("Implement to_binary")


def deskew(gray: np.ndarray) -> np.ndarray:
    """Return a rotation-corrected copy so text lines are horizontal.

    TODO: the receipts are rotated by a small +/- angle. Estimate it (e.g. the
    angle that maximises the variance of the horizontal projection) and rotate
    the image back. Returning the input unchanged will leave bands smeared.
    """
    raise NotImplementedError("Implement deskew")


def segment_lines(binary: np.ndarray) -> list[tuple[int, int]]:
    """Find text-line row bands via a horizontal projection.

    TODO:
      - sum ink across each row (a horizontal projection profile)
      - rows with ink above a small threshold belong to a text band
      - return a list of (y_start, y_end) for each contiguous band, top to bottom
    """
    raise NotImplementedError("Implement segment_lines")
