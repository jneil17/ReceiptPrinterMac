#!/usr/bin/env bash
set -e

echo "=== Receipt Printer Setup ==="
echo

# 1. Install libusb
if [[ "$(uname)" == "Darwin" ]]; then
    if ! brew list libusb &>/dev/null; then
        echo "Installing libusb via Homebrew..."
        brew install libusb
    else
        echo "libusb already installed."
    fi
elif [[ "$(uname)" == "Linux" ]]; then
    if ! dpkg -s libusb-1.0-0-dev &>/dev/null 2>&1; then
        echo "Installing libusb..."
        sudo apt install -y libusb-1.0-0-dev
    else
        echo "libusb already installed."
    fi
fi
echo

# 2. Create venv and install Python deps
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
else
    echo "Virtual environment already exists."
fi
source venv/bin/activate
echo "Installing Python dependencies..."
pip install -q -r requirements.txt
echo

# 3. Discover printer
echo "Let's find your receipt printer."
echo "Make sure it's plugged in and powered on."
echo
TMPFILE=$(mktemp)
python3 find_printer.py "$TMPFILE"

VENDOR_ID=$(grep "^VENDOR_ID=" "$TMPFILE" 2>/dev/null | cut -d= -f2)
PRODUCT_ID=$(grep "^PRODUCT_ID=" "$TMPFILE" 2>/dev/null | cut -d= -f2)
rm -f "$TMPFILE"

if [ -z "$VENDOR_ID" ] || [ -z "$PRODUCT_ID" ]; then
    echo
    echo "Printer not selected. You can re-run ./setup.sh or manually edit .env"
    exit 1
fi

# 4. Write .env
echo "VENDOR_ID=$VENDOR_ID" > .env
echo "PRODUCT_ID=$PRODUCT_ID" >> .env
echo
echo "Saved to .env:"
cat .env
echo

# 5. Test print
echo "Sending test print..."
python3 print.py "Setup complete! Your receipt printer is working."
echo
echo "=== Setup complete! ==="
echo "Usage: python print.py \"Hello world\""
echo "       python print.py notes.txt"
