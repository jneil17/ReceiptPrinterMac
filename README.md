# ReceiptPrinterMac

Print any text on a USB thermal receipt printer from macOS. One command, clean output, no wasted paper.

## Setup

```bash
git clone https://github.com/jneil17/ReceiptPrinterMac.git
cd ReceiptPrinterMac
./setup.sh
```

The setup script will:
1. Install libusb (via Homebrew)
2. Create a Python virtual environment and install dependencies
3. Walk you through selecting your USB receipt printer
4. Send a test print to confirm it works

## Usage

```bash
# From the project directory (with venv activated)
python print.py "Hello world"        # print a string
python print.py notes.txt            # print a text file
echo "Quick note" | python print.py  # print from stdin
```

## Tips & Tricks

### Use from anywhere with an alias

Add this to your `~/.zshrc`:

```bash
alias receipt='/path/to/ReceiptPrinterMac/venv/bin/python /path/to/ReceiptPrinterMac/print.py'
```

Then from any directory:

```bash
receipt "Hello world"
receipt ~/notes.txt
echo "Quick note" | receipt
```

### macOS troubleshooting

- **"Resource busy" error**: Your Mac grabbed the printer. Go to System Settings → Printers & Scanners, remove the receipt printer, and try again.
- **libusb not found**: Run `brew install libusb`.

### Why not just use File → Print?

macOS CUPS treats receipt printers like page printers — it adds margins, formats for letter size, and wastes paper. This script talks directly to the printer via ESC/POS for clean, minimal output.

## Hardware

Works with any 80mm (3 1/8") USB thermal receipt printer that supports ESC/POS — NetumScan, Epson TM series, MUNBYN, etc.
