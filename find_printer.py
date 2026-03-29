#!/usr/bin/env python3
"""Discover USB devices and help identify the receipt printer."""

import sys

import usb.core


def list_devices():
    devices = usb.core.find(find_all=True)
    found = []
    for i, dev in enumerate(devices):
        try:
            manufacturer = dev.manufacturer or "Unknown"
        except (usb.core.USBError, ValueError):
            manufacturer = "Unknown"
        try:
            product = dev.product or "Unknown"
        except (usb.core.USBError, ValueError):
            product = "Unknown"

        info = {
            "index": i,
            "vendor_id": hex(dev.idVendor),
            "product_id": hex(dev.idProduct),
            "manufacturer": manufacturer,
            "product": product,
        }
        found.append(info)
        print(f"  [{i}] Vendor: {info['vendor_id']}, Product: {info['product_id']}, "
              f"Manufacturer: {info['manufacturer']}, Product: {info['product']}")
    return found


def main():
    print("Scanning USB devices...\n")
    devices = list_devices()

    if not devices:
        print("\nNo USB devices found. Is libusb installed?")
        print("  macOS:  brew install libusb")
        print("  Linux:  sudo apt install libusb-1.0-0-dev")
        return None, None

    print(f"\nFound {len(devices)} device(s).")
    while True:
        choice = input("Enter the number of your receipt printer (or 'q' to quit): ").strip()
        if choice.lower() == "q":
            return None, None
        try:
            idx = int(choice)
            if 0 <= idx < len(devices):
                dev = devices[idx]
                print(f"\nSelected: {dev['manufacturer']} {dev['product']}")
                return dev["vendor_id"], dev["product_id"]
            print(f"Please enter a number between 0 and {len(devices) - 1}.")
        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    vendor_id, product_id = main()
    if vendor_id:
        print(f"\nVENDOR_ID={vendor_id}")
        print(f"PRODUCT_ID={product_id}")
        # If an output file was specified, write IDs there for scripted use
        if len(sys.argv) > 1:
            with open(sys.argv[1], "w") as f:
                f.write(f"VENDOR_ID={vendor_id}\n")
                f.write(f"PRODUCT_ID={product_id}\n")
