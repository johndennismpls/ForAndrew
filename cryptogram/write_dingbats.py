#!/usr/bin/env python3
"""write_dingbats.py

Create a small PDF containing the string "hello world" using the built-in
ZapfDingbats font (ReportLab's built-in dingbat font).

Usage:
  python write_dingbats.py -o dingbats_hello.pdf --text "hello world"
"""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter


def main(output: str = "dingbats_hello.pdf", text: str = "hello world"):
    c = canvas.Canvas(output, pagesize=letter)
    width, height = letter

    # Use the built-in ZapfDingbats font
    c.setFont("ZapfDingbats", 24)
    c.drawString(72, height - 72, text)

    c.showPage()
    c.save()
    print(f"Wrote {output}")


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser(description="Write a string using ZapfDingbats to a PDF")
    p.add_argument("-o", "--output", default="dingbats_hello.pdf", help="Output PDF path")
    p.add_argument("--text", default="hello world", help="Text to draw")
    args = p.parse_args()

    main(output=args.output, text=args.text)
