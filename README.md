# OCR Receipt Scanner — Square 1 AI starter

**Part of [Square 1 AI](https://square1-tutor.vercel.app) · Computer Vision · Project 2.**

✅ **Data included.** The dataset is committed in [`dataset/`](dataset/) and is the **same standardized dataset every learner uses** — so results are comparable. It is 100% synthetic and Square 1-owned (no third-party or personal data). You can also download it as a single file from the project page on Square 1.

🖼️ **Computer vision, no heavy downloads.** The core task runs on the included images with the libraries in `requirements.txt` — no model weights or internet needed. The named deep-learning tool is a **stretch goal** only.

MIT licensed — fork it, build on it, put it in your portfolio.

---

# OCR Receipt Scanner — starter

Starter for Square 1 AI **Computer Vision · Project 2**. Read a noisy receipt image and *check that it adds up*.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## The data
The dataset ships in `dataset/` (download it from your project page, Resources → Dataset): `dataset/images/*.png`, `dataset/labels.csv`, and the provided `dataset/glyphs/` templates (`0`–`9`, `dot`, `dollar`).

## Your task
Three tests define the contract — they fail until you implement the stubs in `receipt_ocr/preprocess.py` and `receipt_ocr/read.py`:
```bash
pytest -q
python -m receipt_ocr.cli dataset/images/receipt_0000.png
```
Pipeline: `load_receipt` → `deskew` → `to_binary` (threshold) → `segment_lines` (horizontal projection) → `read_price` (match the price cells against the provided glyph templates) → `reconcile` (sum of item prices == subtotal, and `round(subtotal + tax, 2)` == total). Report your reconciliation rate over the provided set and which receipts (if any) didn't reconcile.

The font is fixed, so deterministic template matching reads the digits — no model, no internet. Full brief, rubric, and references are on your Square 1 project page. MIT licensed.
