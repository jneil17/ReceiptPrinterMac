# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A minimal Python script that prints any text file on a USB thermal receipt printer. One command: `python print.py message.txt`

## Setup

```bash
./setup.sh        # creates venv, installs deps, discovers printer, test prints
```

## Usage

```bash
python print.py "Hello world"        # print a string directly
python print.py notes.txt            # print a text file
echo "Quick note" | python print.py  # print from stdin
```

## Key Technical Details

- **Printer connection**: `escpos.printer.Usb(vendor_id, product_id, 0)` — do NOT call `p.open()`, the constructor handles it. ALWAYS call `p.close()` in a finally block.
- **Line width**: 48 characters with Font A on 80mm paper. Word-wrap long lines, don't truncate.
- **Newlines**: `p.text("string\n")` — MUST include `\n` explicitly.
- **Formatting**: `p.set(align='center', bold=True, width=2, height=2)` for headers.
- **Cut**: `p.cut()` after every print job.
- **macOS**: `brew install libusb` required. If "Resource busy", remove printer from System Preferences → Printers.
- **Don't** use CUPS/macOS print dialog (adds margins, wastes paper).

## Receipt Format

```
================================
     2026-03-29 02:30 PM
================================

Body text here, word-wrapped
at 48 characters per line.

================================
(auto-cut)
```

## Project Structure

Flat layout — no packages, no src/ directory. Just scripts: `print.py`, `find_printer.py`, `setup.sh`.

## Dependencies

python-escpos>=3.0, pyusb>=1.2.1, python-dotenv>=1.0.0, plus libusb system package.
