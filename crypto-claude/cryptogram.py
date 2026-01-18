#!/usr/bin/env python3
"""
Cryptogram Generator
Generates symbol-based cryptograms from input text with visual keys for puzzle solving.
"""

import sys
import random
import json
import argparse
from datetime import datetime
from typing import Dict, Tuple

# 26 geometric Unicode symbols for letter substitution
SYMBOLS = [
#     '■', '●', '▲', '▼', '◆', '◇', '○', '◐', '◑', '★',
#     '☆', '♠', '♣', '♥', '♦', '▪', '▫', '◘', '◙', '◚',
#     '◛', '◉', '◊', '⬟', '⬠', '⬡', '⬢'
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I',
    'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R',
    'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
 ]

ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def generate_key(seed: int = None) -> Tuple[Dict[str, str], Dict[str, str], int]:
    """
    Generate substitution cipher key.

    Args:
        seed: Optional seed for reproducible key generation

    Returns:
        Tuple of (encode_key, decode_key, seed_used)
        - encode_key: Maps letters to symbols
        - decode_key: Maps symbols to letters
        - seed_used: The seed value used (or None if random)
    """
    if seed is not None:
        random.seed(seed)

    # Create shuffled symbol list
    shuffled_symbols = SYMBOLS.copy()
    random.shuffle(shuffled_symbols)

    # Create mappings
    encode_key = {letter: symbol for letter, symbol in zip(ALPHABET, shuffled_symbols)}
    decode_key = {symbol: letter for letter, symbol in zip(ALPHABET, shuffled_symbols)}

    return encode_key, decode_key, seed


def encode_text(text: str, encode_key: Dict[str, str]) -> str:
    """
    Encode text using the substitution key.

    Args:
        text: Original text to encode
        encode_key: Letter-to-symbol mapping

    Returns:
        Encoded text with symbols replacing letters
    """
    encoded = []

    for char in text:
        if char.upper() in ALPHABET:
            # Replace with symbol, preserving case context through position
            encoded.append(encode_key[char.upper()])
        else:
            # Preserve non-alphabetic characters
            encoded.append(char)

    return ''.join(encoded)


def format_console_output(original: str, encoded: str, encode_key: Dict[str, str], decode_key: Dict[str, str], seed: int = None) -> str:
    """
    Format output for console display with sections.

    Args:
        original: Original text
        encoded: Encoded cryptogram
        encode_key: Letter-to-symbol mapping
        decode_key: Symbol-to-letter mapping
        seed: Seed value used (or None)

    Returns:
        Formatted string for console output
    """
    separator = "=" * 60
    output = []

    output.append(separator)
    output.append("ORIGINAL TEXT")
    output.append(separator)
    output.append(original)
    output.append("")

    output.append(separator)
    output.append("ENCODED CRYPTOGRAM")
    output.append(separator)
    output.append(encoded)
    output.append("")

    output.append(separator)
    output.append("SYMBOL KEY")
    output.append(separator)

    # Sort by letter (A-Z) and format in columns
    sorted_items = sorted(encode_key.items(), key=lambda x: x[0])

    # Display in 4 columns
    col_width = 15
    for i in range(0, len(sorted_items), 4):
        row = sorted_items[i:i+4]
        row_str = "  ".join([f"{letter} → {symbol}" for letter, symbol in row])
        output.append(row_str)

    if seed is not None:
        output.append("")
        output.append(f"Seed: {seed}")

    return "\n".join(output)


def generate_json_output(original: str, encoded: str, decode_key: Dict[str, str], seed: int = None) -> str:
    """
    Generate JSON output.

    Args:
        original: Original text
        encoded: Encoded cryptogram
        decode_key: Symbol-to-letter mapping
        seed: Seed value used (or None)

    Returns:
        JSON string with pretty printing
    """
    output = {
        "original": original,
        "encoded": encoded,
        "key": decode_key,
        "seed": seed
    }

    return json.dumps(output, indent=2, ensure_ascii=False)


def generate_pdf(encoded: str, encode_key: Dict[str, str], decode_key: Dict[str, str], seed: int = None, font_size: int = 12) -> str:
    """
    Generate PDF file with cryptogram and key.

    Args:
        encoded: Encoded cryptogram
        encode_key: Letter-to-symbol mapping
        decode_key: Symbol-to-letter mapping
        seed: Seed value used (or None)
        font_size: Base font size for PDF (all other sizes scale proportionally)

    Returns:
        Filename of generated PDF
    """
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.lib.units import inch
        from reportlab.pdfgen import canvas
        from reportlab.lib.styles import getSampleStyleSheet
        from reportlab.platypus import Paragraph, Frame

    except ImportError:
        print("Warning: ReportLab not installed. PDF generation skipped. Install with: pip install reportlab", file=sys.stderr)
        return None

    # Generate timestamp-based filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"cryptogram_{timestamp}.pdf"

    try:
        # Create PDF
        c = canvas.Canvas(filename, pagesize=letter)
        width, height = letter

        # Calculate relative font sizes
        title_size = int(font_size * 1.33)
        text_size = int(font_size * 2)
        key_header_size = font_size
        key_item_size = int(font_size * 0.83)
        seed_size = int(font_size * 0.75)

        # Set up fonts
        c.setFont("Courier", font_size)

        # Title
        c.setFont("Courier-Bold", title_size)
        c.drawCentredString(width / 2, height - 1 * inch, "CRYPTOGRAM PUZZLE")

        # Encoded text (centered with wide margins)
        c.setFont("Courier", text_size)
        y_position = height - 6 * inch
        left_margin = 1.5 * inch
        right_margin = width - 1.5 * inch
        max_width = right_margin - left_margin

        # Split encoded text into lines that fit
        words = encoded.split(' ')
        lines = []
        current_line = ""

        for word in words:
            test_line = current_line + word + " " if current_line else word + " "
            # Rough character width estimation for Courier
            if len(test_line) * 7 < max_width:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line.strip())
                current_line = word + " "

        if current_line:
            lines.append(current_line.strip())

        # Draw encoded text lines with underscores above each letter
        for line in lines:
            # Add spacing between encoded letters
            letter_spacing = text_size * 0.3  # Extra spacing for encoded letters

            # Calculate total line width including spacing
            line_width_with_spacing = 0
            for char in line:
                char_width = c.stringWidth(char, "Courier", text_size)
                line_width_with_spacing += char_width
                if char in decode_key:
                    line_width_with_spacing += letter_spacing

            # Starting x position for centered text
            x_start = (width - line_width_with_spacing) / 2
            x_pos = x_start

            # Draw each character with underscore above if it's a symbol
            for char in line:
                char_width = c.stringWidth(char, "Courier", text_size)

                # Draw underscore above encoded letters (symbols)
                if char in decode_key:
                    underscore_y = y_position + text_size * 2
                    # Center underscore over character with spacing
                    underscore_x = x_pos + (char_width + letter_spacing) / 2 - c.stringWidth("_", "Courier", text_size) / 2
                    c.drawString(underscore_x, underscore_y, "_")

                # Draw the character
                c.drawString(x_pos, y_position, char)
                x_pos += char_width

                # Add extra spacing after encoded letters
                if char in decode_key:
                    x_pos += letter_spacing

            y_position -= 0.3 * inch

        # Key table (alphabetical order)
        y_position -= 0.5 * inch
        c.setFont("Courier-Bold", key_header_size)
        c.drawCentredString(width / 2, y_position, "SYMBOL KEY")

        y_position -= 0.3 * inch
        c.setFont("Courier", key_item_size)

        # Sort by encode key (letter A-Z)
        sorted_items = sorted(encode_key.items(), key=lambda x: x[1])

        # Display in 2 columns
        cols = 2
        col_width = (right_margin - left_margin) / cols
        items_per_col = (len(sorted_items) + cols - 1) // cols

        for col in range(cols):
            x_pos = left_margin + col * col_width
            y_pos = y_position

            start_idx = col * items_per_col
            end_idx = min(start_idx + items_per_col, len(sorted_items))

            for letter, symbol in sorted_items[start_idx:end_idx]:
                c.drawString(x_pos, y_pos, f"{symbol}  →  {letter}")
                y_pos -= 0.25 * inch

        # Add seed if present
        if seed is not None:
            c.setFont("Courier", seed_size)
            c.drawString(left_margin, 0.75 * inch, f"Seed: {seed}")

        # Save PDF
        c.save()
        return filename

    except Exception as e:
        print(f"Warning: Could not write PDF file. {str(e)}", file=sys.stderr)
        return None


def main():
    """Main entry point for the cryptogram generator."""
    parser = argparse.ArgumentParser(
        description='Generate symbol-based cryptograms from text input.',
        add_help=False  # No built-in help as per spec
    )

    parser.add_argument('text', type=str, help='Text to encode')
    parser.add_argument('--seed', type=int, default=None, help='Seed for reproducible key generation')
    parser.add_argument('--json', action='store_true', dest='output_json', help='Output as JSON')
    parser.add_argument('--pdf', action='store_true', help='Generate PDF file')
    parser.add_argument('--fontSize', type=int, default=12, help='Base font size for PDF (default: 12)')

    try:
        args = parser.parse_args()
    except SystemExit:
        # argparse calls sys.exit on error, we catch it here for consistent error handling
        sys.exit(1)

    # Generate key
    encode_key, decode_key, seed_used = generate_key(args.seed)

    # Encode text
    encoded = encode_text(args.text, encode_key)

    # Output based on flags
    if args.output_json:
        print(generate_json_output(args.text, encoded, decode_key, seed_used))
    else:
        print(format_console_output(args.text, encoded, encode_key, decode_key, seed_used))

    # Generate PDF if requested
    if args.pdf:
        pdf_filename = generate_pdf(encoded, encode_key, decode_key, seed_used, args.fontSize)
        if pdf_filename:
            print(f"\nPDF generated: {pdf_filename}", file=sys.stderr)


if __name__ == "__main__":
    main()
