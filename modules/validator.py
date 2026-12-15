import os

def check_firmware(path):
    if not os.path.exists(path):
        print("[!] Path firmware tidak ditemukan!")
        return False
    
    files = os.listdir(path)
    print(f"[*] Menganalisis file di {path}...")
    
    if any("scatter" in f.lower() for f in files):
        print("[+] Terdeteksi Firmware MediaTek (Scatter-loading ditemukan).")
        return "MTK"
    elif any("rawprogram" in f.lower() for f in files):
        print("[+] Terdeteksi Firmware Qualcomm (XML rawprogram ditemukan).")
        return "QUALCOMM"
    elif any("flash-all" in f.lower() or f.endswith(".zip") for f in files):
        print("[+] Terdeteksi Firmware Fastboot Standard.")
        return "FASTBOOT"
    else:
        print("[!] Format firmware tidak dikenali atau tidak lengkap!")
        return "UNKNOWN"
