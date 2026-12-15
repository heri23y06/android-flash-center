import platform
import os

def check_platform():
    if os.path.exists("/data/data/com.termux") or "aarch64" in platform.machine():
        return "Termux (Android)"
    return f"PC ({platform.system()} {platform.machine()})"

def scan_usb_devices(plat):
    print(f"[*] Scanning USB devices on {plat}...")
    if "Termux" in plat:
        print("[*] Menggunakan termux-usb / OTG API Android 14...")
        os.system("lsusb 2>/dev/null || termux-usb -l")
    else:
        os.system("lsusb 2>/dev/null || system_profiler SPUSBDataType 2>/dev/null || wmic path Win32_USBHub get Description")
