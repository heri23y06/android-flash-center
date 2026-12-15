import subprocess

def device_repair_info():
    print("\n--- DEVICE REPAIR INFORMATION ---")
    try:
        model = subprocess.check_output(["adb", "shell", "getprop", "ro.product.model"], text=True).strip()
        android_ver = subprocess.check_output(["adb", "shell", "getprop", "ro.build.version.release"], text=True).strip()
        serial = subprocess.check_output(["adb", "get-serialno"], text=True).strip()
        print(f"Model Perangkat : {model}")
        print(f"Versi Android   : {android_ver}")
        print(f"Serial Number   : {serial}")
    except Exception as e:
        print(f"Gagal mengambil info ADB: {e}")
