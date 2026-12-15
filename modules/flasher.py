import subprocess
import os

def flashing_center():
    print("\n--- FLASHING CENTER ---")
    print("1. Flash Fastboot Image (boot/recovery/vbmeta)")
    choice = input("Pilih (1): ").strip()
    if choice == '1':
        img_type = input("Partisi target (boot/recovery/vbmeta): ").strip()
        img_path = input("Path file image (.img): ").strip()
        if os.path.exists(img_path):
            cmd = ["fastboot", "flash", img_type, img_path]
            print(f"Mengeksekusi: {' '.join(cmd)}")
            res = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True)
            print(res)
        else:
            print("File image tidak ditemukan!")
