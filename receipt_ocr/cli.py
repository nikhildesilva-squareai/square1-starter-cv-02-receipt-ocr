"""CLI:  python -m receipt_ocr.cli dataset/images/receipt_0000.png"""
import argparse

from .preprocess import load_receipt, to_binary, deskew, segment_lines
from .read import load_glyphs, read_price, reconcile


def main() -> None:
    ap = argparse.ArgumentParser(description="Read a receipt and reconcile its total.")
    ap.add_argument("image", help="Path to a receipt PNG")
    ap.add_argument("--glyphs", default="dataset/glyphs", help="Glyph template dir")
    args = ap.parse_args()

    gray = load_receipt(args.image)
    gray = deskew(gray)
    binary = to_binary(gray)
    bands = segment_lines(binary)
    glyphs = load_glyphs(args.glyphs)

    print(f"Found {len(bands)} text lines")
    # TODO: for each band, crop the right-hand price strip, read it with
    # read_price(...), collect item prices + the total, then reconcile(...)
    # and print whether the receipt adds up.


if __name__ == "__main__":
    main()
