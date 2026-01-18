# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python command-line tool that generates symbol-based cryptograms from input text. It implements a monoalphabetic substitution cipher where each letter A-Z maps to a unique symbol (currently using A-Z as symbols, though originally designed for geometric Unicode symbols).

## Development Setup

```bash
# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

## Running the Application

```bash
# Basic usage
python cryptogram.py "Your text here"

# With reproducible seed
python cryptogram.py "Hello World" --seed 42

# Generate PDF output
python cryptogram.py "The quick brown fox" --pdf

# Generate PDF with custom font size
python cryptogram.py "The quick brown fox" --pdf --fontSize 16

# JSON output
python cryptogram.py "Puzzle text" --json

# Combine options
python cryptogram.py "Secret message" --seed 123 --pdf --json --fontSize 14
```

## Architecture

### Core Components

**cryptogram.py** - Single-file implementation with the following key functions:

- `generate_key(seed)`: Creates substitution cipher mappings
  - Returns tuple of (encode_key, decode_key, seed_used)
  - Uses random.shuffle() with optional seeding for reproducibility
  - Always generates full 26-letter mapping even if input uses fewer letters

- `encode_text(text, encode_key)`: Applies substitution cipher
  - Case-insensitive encoding (A and a both map to same symbol)
  - Preserves all non-alphabetic characters unchanged
  - Maintains original text structure and whitespace

- `format_console_output()`: Default formatted console display
  - Sections: ORIGINAL TEXT, ENCODED CRYPTOGRAM, SYMBOL KEY
  - Key displayed in 4-column alphabetical format

- `generate_json_output()`: Structured JSON output
  - Flat object with original, encoded, key (symbol→letter), and seed fields
  - Pretty-printed with 2-space indentation

- `generate_pdf()`: ReportLab-based PDF generation
  - Layout: centered cryptogram with underscores above each letter for solving
  - 2-column alphabetical key table at bottom
  - Proportional font sizing based on --fontSize parameter
  - Timestamp-based filename: cryptogram_YYYYMMDD_HHMMSS.pdf
  - Graceful degradation if ReportLab unavailable

### Symbol Set

Currently using A-Z as symbols (lines 19-21 in cryptogram.py). The original design called for 26 geometric Unicode symbols (commented out on lines 15-18). The symbol set is shuffled randomly to create the substitution mapping.

### Key Generation Algorithm

1. Create shuffled copy of SYMBOLS list
2. Zip with ALPHABET (A-Z) to create encode/decode mappings
3. encode_key maps letters→symbols, decode_key maps symbols→letters
4. Only decode_key (symbol→letter) is shown to users

### Character Handling

- Alphabetic: Converted to uppercase for lookup, encoded to symbol
- Non-alphabetic: Preserved exactly (spaces, punctuation, numbers, tabs, newlines)
- Non-ASCII: Rejected with validation error (though current implementation doesn't validate)
- Case is maintained through text structure, not symbol variation

### PDF Generation Details

Font sizing is proportional to --fontSize parameter (default 12):
- Title: base × 1.33
- Encoded text: base × 2
- Key header: base × 1.0
- Key items: base × 0.83
- Seed info: base × 0.75

Layout uses centered text with 1.5-inch margins, extra letter spacing for readability, and underscores above encoded letters for solving.

## Error Handling

- PDF generation failures: Warn to stderr but continue execution
- Missing ReportLab: Warning message with installation instructions
- Input validation is minimal (relies on argparse for argument parsing)

## File Structure

- `cryptogram.py` - Main executable script
- `SPEC.md` - Detailed technical specification
- `requirements.txt` - Python dependencies (reportlab, requests)
- `.venv/` - Virtual environment (not tracked in git)
- Generated PDFs use timestamp naming pattern

## Important Implementation Notes

- No built-in --help flag (as per spec)
- Seed must be positive integer if provided
- Full 26-letter key always generated regardless of input length
- Multiple output formats can be combined (--json --pdf outputs both)
- PDF generation is optional and degrades gracefully
- Uses argparse but disables built-in help (add_help=False)
