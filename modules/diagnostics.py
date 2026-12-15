import subprocess

def run_adb(args):
    try:
        return subprocess.check_output(["adb"] + args, stderr=subprocess.STDOUT, text=True)
    except Exception as e:
        return f"Error: {e}"

def bootloop_diagnostic():
    print("\n--- BOOTLOOP DIAGNOSTIC ---")
    print("1. Cek Last Kmsg / Kernel Crash Log")
    print("2. Capture Logcat (10 baris terakhir)")
    print("3. Force Reboot ke Bootloader/Fastboot")
    choice = input("Pilih (1-3): ").strip()
    if choice == '1':
        print(run_adb(["shell", "cat", "/proc/last_kmsg"]))
    elif choice == '2':
        print(run_adb(["logcat", "-d", "-t", "10"]))
    elif choice == '3':
        print(run_adb(["reboot", "bootloader"]))
