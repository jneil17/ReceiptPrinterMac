#!/usr/bin/env python3
"""Print text on a USB thermal receipt printer."""

import os
import sys
import textwrap
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from escpos.printer import Usb

LINE_WIDTH = 48
SEPARATOR = "=" * LINE_WIDTH


def get_printer():
    load_dotenv()
    vendor_id = os.getenv("VENDOR_ID")
    product_id = os.getenv("PRODUCT_ID")

    if not vendor_id or not product_id:
        print("Error: VENDOR_ID and PRODUCT_ID not set. Run ./setup.sh first.", file=sys.stderr)
        sys.exit(1)

    return Usb(int(vendor_id, 16), int(product_id, 16), 0)


def format_body(text):
    lines = []
    for line in text.splitlines():
        if line.strip() == "":
            lines.append("")
        else:
            lines.extend(textwrap.wrap(line, width=LINE_WIDTH))
    return "\n".join(lines)


def print_receipt(text):
    p = get_printer()
    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %I:%M %p")

        # Header
        p.set(align="center")
        p.text(SEPARATOR + "\n")
        p.text(timestamp.center(LINE_WIDTH) + "\n")
        p.text(SEPARATOR + "\n")
        p.text("\n")

        # Body
        p.set(align="left")
        p.text(format_body(text) + "\n")
        p.text("\n")

        # Footer
        p.set(align="center")
        p.text(SEPARATOR + "\n")
        p.text("\n")
        p.cut()
    finally:
        p.close()


def get_text():
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        path = Path(arg).expanduser()
        if path.is_file():
            return path.read_text()
        if path.suffix or os.sep in arg or arg.startswith("~"):
            print(f"Error: File not found: {arg}", file=sys.stderr)
            sys.exit(1)
        return arg
    elif not sys.stdin.isatty():
        return sys.stdin.read()
    else:
        print("Usage: python print.py \"text to print\"", file=sys.stderr)
        print("       python print.py file.txt", file=sys.stderr)
        print("       echo \"text\" | python print.py", file=sys.stderr)
        sys.exit(1)


def main():
    text = get_text().strip()
    if not text:
        print("Error: No text to print.", file=sys.stderr)
        sys.exit(1)
    print_receipt(text)
    print("Printed successfully.")


if __name__ == "__main__":
    main()
