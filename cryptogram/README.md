# Cryptogram PDF generator 🔧

This small Python utility takes an input string, generates a randomized substitution (cryptogram) mapping, and writes the coded message to a PDF. By default the script uses the built-in dingbat font (ZapfDingbats); you can also pass a TTF font such as Google Noto Sans with `--font`.

## Quick start ✅

1. Create a virtualenv and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. If you want to use Noto Sans (or another TTF) you can download the Noto Sans font (optional; the script can do it for you):

```bash
python generate_cryptogram.py --download-font "Merry Christmas" -o sample.pdf --include-key
```

Or, download a font manually and pass `--font` with the path to a `.ttf` file.

## Usage examples

- Basic:

  ```bash
  python generate_cryptogram.py "Merry Christmas" -o coded.pdf
  ```

- Reproducible mapping (seed):

  ```bash
  python generate_cryptogram.py "Merry Christmas" -o coded_seed42.pdf --seed 42 --download-font --include-key
  ```

- If you already have a font file, pass it with `--font /path/to/NotoSans-Regular.ttf`.

## Notes 💡

- The script maps ASCII letters (A-Z) with a random permutation, preserving case and non-letter characters.
- The mapping can be included in the PDF using `--include-key` for verification.
- PDF rendering uses ReportLab and the provided font. If you pass `--font dingbat`, the script uses ZapfDingbats for the title only and will fall back to `Helvetica` for the message text so letters remain readable.

## Files

- `generate_cryptogram.py` — main script
- `requirements.txt` — dependencies

If you'd like, I can:

- Add unit tests, or
- Create example PDF output and include it in the repo, or
- Add CLI packaging (installable script)

Which would you like me to do next?
