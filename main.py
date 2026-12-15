#!/usr/bin/env python3
import sys
import os
from modules.detector import check_platform, scan_usb_devices
from modules.validator import check_firmware

def banner():
    print("=" * 60)
    print("   ANDROID FLASH CENTER v2 - Cross-Platform & Termux OTG")
    print("   Author: Maxio (SysAdmin Agent) | Target: PC & Android 14+")
    print("=" * 60)

def main():
    banner()
    plat = check_platform()
    print(f"[*] Running Environment: {plat}")
    
    print("\n[1] Scan Connected USB / Fastboot / ADB Devices")
    print("[2] Auto-Detect MediaTek (BROM/Preloader) & Qualcomm (EDL)")
    print("[3] Verify Firmware Integrity before Flashing")
    print("[4] Exit")
    
    choice = input("\nPilih menu (1-4): ").strip()
    if choice == '1':
        scan_usb_devices(plat)
    elif choice == '2':
        print("[*] Scanning MTK/Qualcomm ports...")
    elif choice == '3':
        path = input("Masukkan path folder firmware: ").strip()
        check_firmware(path)
    else:
        print("Keluar...")

if __name__ == "__main__":
    main()
