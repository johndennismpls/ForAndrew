from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os
import sys


APPLE_SYMBOLS_PATHS = [
    "/System/Library/Fonts/Supplemental/Apple Symbols.ttf",
    "/System/Library/Fonts/Apple Symbols.ttf",
    "/Library/Fonts/Apple Symbols.ttf",
]


def find_apple_symbols() -> str | None:
    for p in APPLE_SYMBOLS_PATHS:
        if os.path.exists(p):
            return p
    return None


def main(output: str = "apple_symbols_hello.pdf", text: str = "hello world"):
    path = find_apple_symbols()
    if not path:
        print(
            "Error: Apple Symbols TTF not found. Expected it at one of:\n"
            + "\n".join(APPLE_SYMBOLS_PATHS),
            file=sys.stderr,
        )
        raise FileNotFoundError("Apple Symbols TTF not found on this system.")

    # Register & embed Apple Symbols
    pdfmetrics.registerFont(TTFont("AppleSymbols", path))

    c = canvas.Canvas(output, pagesize=letter)
    width, height = letter
    c.setFont("AppleSymbols", 24)
    c.drawString(72, height - 72, text)
    c.showPage()
    c.save()
    print(f"Wrote {output} (registered Apple Symbols from: {path})")


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser(description="Write text to a PDF using Apple Symbols (hard-coded)")
    p.add_argument("-o", "--output", default="apple_symbols_hello.pdf", help="Output PDF path")
    p.add_argument("--text", default="hello world", help="Text to draw (use \\uXXXX for Unicode)")
    args = p.parse_args()

    main(output=args.output, text=args.text)