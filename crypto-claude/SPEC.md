# Cryptogram Generator - Technical Specification

## Overview
A Python 3 command-line tool that generates symbol-based cryptograms from input text, producing encoded output with a visual key for puzzle solving.

## Core Functionality

### Cipher Type
- **Letter-based monoalphabetic substitution cipher**
- Each letter (A-Z) maps to exactly one unique letter symbol
- Maintains word patterns and structure for classic puzzle-solving experience

### Symbol Set
26 letters used as substitution symbols:
```
A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
```
Note: These are shuffled randomly to create the substitution mapping.

### Character Handling
- **Alphabetic characters**: Case-insensitive encoding (A and a both map to the same symbol)
- **Preserve case in output**: Original case is maintained visually in the output
- **Non-alphabetic characters**: Preserved unchanged (spaces, punctuation, numbers pass through)
- **Unicode/non-ASCII**: Reject input entirely with error message if non-ASCII characters detected

## Key Generation

### Random vs. Deterministic
- **Default**: Fully random generation (each run produces a new unique key)
- **Optional seed**: `--seed <integer>` flag for reproducible deterministic keys
  - Seed must be a positive integer (1, 2, 3, ...)
  - Same seed always produces the same symbol-to-letter mapping
  - Accept any positive integer Python can handle

### Symbol Assignment
- Random shuffle of the 26 symbols for each generation
- No patterns or visual ordering that might aid solving
- Full 26-letter alphabet mapping generated even if input uses fewer unique letters

### Key Structure
Minimal key with conditional metadata:
- Symbol-to-letter mappings (decode direction only)
- Seed value field: included in all keys, set to `null` if random generation
- No timestamps, text previews, or other metadata

## Input Handling

### Input Methods
- **Primary**: Command-line positional argument
  ```bash
  python cryptogram.py "Your text here"
  ```

### Input Validation
- Check input is not empty (fail with error if blank)
- Reject if non-ASCII characters detected
- No size limits - process any length text

### Text Formatting
- Preserve all whitespace exactly as input (line breaks, multiple spaces, tabs)
- Maintain original paragraph structure in output

## Output Formats

### 1. Console Output (Default)
**Structure**: Sections with headers and separators

```
============================================
ORIGINAL TEXT
============================================
Your input text here...

============================================
ENCODED CRYPTOGRAM
============================================
■◆◊● ▲◙◐◊★ ★▼○★ ☆▼●▼...

============================================
SYMBOL KEY
============================================
■ → A    ▪ → N
● → B    ▫ → O
▲ → C    ◘ → P
...
```

### 2. JSON Output (--json flag)
**Structure**: Flat object with metadata fields

```json
{
  "original": "Your input text here",
  "encoded": "■◆◊● ▲◙◐◊★ ★▼○★...",
  "key": {
    "■": "A",
    "●": "B",
    "▲": "C",
    ...
  },
  "seed": 12345
}
```

- Pretty-printed with 2-space indentation
- Key stored as object with symbol keys mapping to letters
- Seed field always present (null if random)

### 3. PDF Output (--pdf flag)
**Layout**: Centered with wide margins

**Components**:
- Encoded cryptogram text at top (centered)
- Side-by-side alphabetical key reference table (A-Z order)
- Monospace font (Courier) for alignment consistency
- Symbol key included in PDF (no separate key file generated)

**Font Sizing**: Controlled by `--fontSize` flag (default: 12)
- Title: base_size × 1.33
- Encoded text: base_size × 0.92
- Key header: base_size × 1.0
- Key items: base_size × 0.83
- Seed info: base_size × 0.75

**File Naming**: Auto-generated timestamp-based
```
cryptogram_YYYYMMDD_HHMMSS.pdf
```

**Error Handling**: If PDF generation fails (missing ReportLab, disk issues):
- Warn user with clear error message
- Continue with console output
- Do not abort execution

**Dependencies**: Requires ReportLab library
- Not bundled with script
- User must install separately: `pip install reportlab`

## Command-Line Interface

### Style
Hybrid approach: positional argument for text, optional flags for everything else

### Flags
```
TEXT                    Positional argument - the text to encode
--seed INTEGER          Use specific seed for reproducible key generation
--json                  Output results as JSON to stdout
--pdf                   Generate PDF file with cryptogram and key
--fontSize INTEGER      Base font size for PDF (default: 12, all sizes scale proportionally)
```

### Examples
```bash
# Basic usage
python cryptogram.py "Hello World"

# With reproducible seed
python cryptogram.py "Hello World" --seed 42

# Generate PDF
python cryptogram.py "The quick brown fox" --pdf

# Generate PDF with larger font
python cryptogram.py "The quick brown fox" --pdf --fontSize 16

# JSON output
python cryptogram.py "Puzzle text" --json

# Combine options
python cryptogram.py "Secret message" --seed 123 --pdf --json --fontSize 14
```

### Help System
No built-in `--help` flag. Documentation provided in external README file.

## Technical Implementation Details

### Python Version
Python 3.6+ (for f-string support)

### Dependencies
- **Core**: Standard library only (`random`, `string`, `json`, `datetime`, `sys`, `argparse`)
- **Optional**: `reportlab` for PDF generation (graceful degradation if missing)

### Symbol Uniqueness
- No runtime validation of symbol set uniqueness
- Handle issues dynamically if they occur
- Assume hardcoded symbol list is correct

### Random Seeding
When `--seed` is provided:
```python
import random
random.seed(seed_value)
```

When no seed (random generation):
```python
import random
# Use default random seeding
```

### Key Generation Algorithm
1. Create list of 26 letters: A-Z
2. Create copy of symbol list
3. Shuffle symbol list (with seed if provided)
4. Zip letters with shuffled symbols
5. Create dictionary mapping letters to symbols (for encoding)
6. Create reverse dictionary mapping symbols to letters (for output/key)

### Encoding Process
1. Validate input (not empty, ASCII only)
2. Generate random key (or from seed)
3. Iterate through input text character by character:
   - If alphabetic: convert to uppercase, lookup symbol, apply with original case
   - If non-alphabetic: preserve as-is
4. Format and output results

### Case Handling in Encoding
- Convert input character to uppercase for lookup
- If original character was lowercase, output symbol in "lowercase context" (same symbol, just tracking for consistency)
- Since output preserves position/structure, case is implicitly maintained through text structure

## Error Handling

### Input Errors
- Empty string: Exit with error "Error: Input text cannot be empty"
- Non-ASCII characters: Exit with error "Error: Input contains non-ASCII characters. Only ASCII text is supported."

### PDF Generation Errors
- ReportLab not installed: Warn "Warning: ReportLab not installed. PDF generation skipped. Install with: pip install reportlab"
- File write errors: Warn "Warning: Could not write PDF file. [error details]"
- Continue execution and output to console

### Seed Validation
- Non-integer seed: Exit with error "Error: Seed must be a positive integer"
- Negative or zero seed: Exit with error "Error: Seed must be a positive integer (greater than 0)"

## Output Behavior

### Console Output
- Always output to stdout
- Formatted with section headers
- Standard verbosity (headers + content, no excessive metadata)

### File Output
- PDF only generated if `--pdf` flag present
- Key is included in PDF, not saved to separate file
- JSON goes to stdout, not to file (user can redirect if desired)

### Multiple Output Flags
Can combine flags:
- `--json`: JSON to stdout
- `--pdf`: PDF file created
- `--json --pdf`: Both JSON to stdout AND PDF file created
- Default (no flags): Formatted console output only

## Edge Cases

### Input With Few Unique Letters
- Generate full 26-symbol key regardless
- Unused symbols simply won't appear in encoded output
- No warnings about unused mappings

### Very Long Input
- No size limits or chunking
- Process entire input as single cryptogram
- PDF will paginate automatically if needed (ReportLab handles this)

### Whitespace-Only Input
- After stripping: empty string
- Triggers empty input validation error

### Numbers and Punctuation Only
- Valid input (passes validation)
- Output will be identical to input (no letters to encode)
- Key still generated but won't be used

## Functional Requirements Checklist

- [x] Accept text input via command-line argument
- [x] Generate random symbol-based substitution key
- [x] Support optional seed for reproducible keys
- [x] Encode alphabetic characters to geometric Unicode symbols
- [x] Preserve case, punctuation, numbers, and whitespace
- [x] Output encoded text to console with formatted sections
- [x] Output symbol-to-letter key (decode direction)
- [x] Support JSON output format
- [x] Support PDF output format with key table
- [x] Validate input for emptiness and ASCII-only
- [x] Handle PDF generation failures gracefully
- [x] Use timestamp-based PDF filenames
- [x] Alphabetize key table in PDF (A-Z)
- [x] Use monospace fonts in PDF
- [x] Pretty-print JSON output
- [x] Reject non-ASCII input
- [x] Generate full 26-letter keys
- [x] Use specific 26-symbol geometric set
- [x] Case-insensitive symbol mapping
- [x] Encode-only (no decode functionality)

## Future Considerations (Out of Scope)

- Decode/solve functionality
- Interactive solving interface
- Custom symbol set configuration
- File input support
- Multiple output file formats (HTML, plain text files)
- Frequency analysis hints
- Progressive difficulty levels
- Key history/database
- Terminal color output
- Built-in help system

## File Structure

```
crypto-claude/
├── cryptogram.py          # Main script
├── SPEC.md               # This specification
└── README.md             # User documentation (to be created)
```

## Testing Scenarios

### Basic Functionality
1. Simple text encoding: `python cryptogram.py "Hello World"`
2. With seed: `python cryptogram.py "Test" --seed 42`
3. PDF generation: `python cryptogram.py "Test" --pdf`
4. JSON output: `python cryptogram.py "Test" --json`
5. Combined flags: `python cryptogram.py "Test" --seed 42 --pdf --json`

### Edge Cases
1. Empty input: `python cryptogram.py ""`
2. Unicode input: `python cryptogram.py "Héllo"`
3. Numbers only: `python cryptogram.py "123456"`
4. Punctuation only: `python cryptogram.py "!@#$%"`
5. Very long text (1000+ characters)
6. Multi-line input with paragraphs
7. Mixed case: `python cryptogram.py "HeLLo WoRLd"`

### Error Handling
1. Missing ReportLab with --pdf flag
2. Invalid seed: `python cryptogram.py "Test" --seed -5`
3. Non-integer seed: `python cryptogram.py "Test" --seed abc`
4. Disk full scenario (PDF write failure)

## Success Criteria

The implementation is complete when:
1. All functional requirements are met
2. All testing scenarios pass
3. Error handling is robust and user-friendly
4. Output formatting matches specification
5. PDF generation works with ReportLab installed
6. Graceful degradation when ReportLab is missing
7. Code is clean, readable, and well-organized
8. Seed-based generation is truly reproducible
