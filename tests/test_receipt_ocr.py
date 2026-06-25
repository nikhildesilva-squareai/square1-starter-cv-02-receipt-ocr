"""Contract tests — fail against the starter stubs; make them pass.

These use tiny in-test arrays only (numpy + Pillow + stdlib) so they run
anywhere. They never read the big dataset.
"""
import numpy as np
from PIL import Image

from receipt_ocr import load_receipt, segment_lines, load_labels, reconcile


def test_load_receipt_and_labels(tmp_path):
    # a tiny 4x3 grayscale receipt image
    img_path = tmp_path / "r.png"
    Image.fromarray(np.array([[0, 128, 255]] * 4, dtype=np.uint8), mode="L").save(img_path)
    gray = load_receipt(str(img_path))
    assert isinstance(gray, np.ndarray) and gray.ndim == 2
    assert gray.shape == (4, 3)

    # a tiny labels.csv with one receipt row (items as JSON)
    csv_path = tmp_path / "labels.csv"
    csv_path.write_text(
        "image,items,subtotal,tax,total\n"
        'r.png,"[{""name"":""MILK"",""price"":2.00}]",2.00,0.20,2.20\n',
        encoding="utf-8",
    )
    rows = load_labels(str(csv_path))
    assert len(rows) == 1
    assert isinstance(rows[0]["items"], list)
    assert rows[0]["items"][0]["name"] == "MILK"


def test_segment_lines_finds_bands():
    # binary image: two ink bands (rows 1-2 and 5-6) separated by blank rows
    binary = np.zeros((8, 10), dtype=bool)
    binary[1:3, 2:8] = True
    binary[5:7, 2:8] = True
    bands = segment_lines(binary)
    assert len(bands) == 2
    (y0a, y1a), (y0b, y1b) = bands[0], bands[1]
    assert y0a <= 1 and y1a >= 2          # first band covers rows 1-2
    assert y0b <= 5 and y1b >= 6          # second band covers rows 5-6


def test_reconcile_total():
    items = [{"name": "A", "price": 1.50}, {"name": "B", "price": 2.50}]
    # subtotal == sum(prices) == 4.00 ; total == round(subtotal + tax, 2)
    assert reconcile(items, subtotal=4.00, tax=0.40, total=4.40) is True
    # total is off -> must not reconcile
    assert reconcile(items, subtotal=4.00, tax=0.40, total=9.99) is False
