#!/usr/bin/env python3
import sys
import os
from modules.detector import check_platform, scan_usb_devices
from modules.validator import check_firmware
from modules.recovery import recovery_menu
from modules.diagnostics import bootloop_diagnostic
from modules.repair_info import device_repair_info
from modules.flasher import flashing_center

def banner():
    print("=" * 60)
    print("   ANDROID FLASH CENTER v2 - Cross-Platform & Termux OTG")
    print("   Author: Maxio (SysAdmin Agent) | Target: PC & Android 14+")
    print("=" * 60)

def main():
    while True:
        banner()
        plat = check_platform()
        print(f"[*] Running Environment: {plat}\n")
        
        print("[1] Scan Connected USB / Fastboot / ADB Devices")
        print("[2] Auto-Detect MediaTek & Qualcomm Ports")
        print("[3] Firmware Compatibility Check")
        print("[4] Recovery Manager (Sideload / Wipe)")
        print("[5] Bootloop Diagnostic & Logcat")
        print("[6] Flashing Center (Fastboot Image)")
        print("[7] Device Repair Information")
        print("[8] Exit")
        
        choice = input("\nPilih menu (1-8): ").strip()
        if choice == '1':
            scan_usb_devices(plat)
        elif choice == '2':
            print("[*] Scanning MTK/Qualcomm ports...")
            os.system("ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null || echo 'Tidak ada port serial aktif'")
        elif choice == '3':
            path = input("Masukkan path folder firmware: ").strip()
            check_firmware(path)
        elif choice == '4':
            recovery_menu()
        elif choice == '5':
            bootloop_diagnostic()
        elif choice == '6':
            flashing_center()
        elif choice == '7':
            device_repair_info()
        elif choice == '8':
            print("Keluar dari Android Flash Center.")
            break
        else:
            print("Pilihan tidak valid!")
        
        input("\nTekan Enter untuk melanjutkan...")

if __name__ == "__main__":
    main()
