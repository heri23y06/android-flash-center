import subprocess

def run_adb(args):
    try:
        return subprocess.check_output(["adb"] + args, stderr=subprocess.STDOUT, text=True)
    except Exception as e:
        return f"Error: {e}"

def recovery_menu():
    print("\n--- RECOVERY MANAGER ---")
    print("1. ADB Sideload Update (OTA / Custom ZIP)")
    print("2. Wipe Data / Factory Reset")
    print("3. Wipe Cache Partition")
    print("4. Reboot to System")
    choice = input("Pilih (1-4): ").strip()
    if choice == '1':
        zip_path = input("Path file ZIP untuk sideload: ").strip()
        print(run_adb(["sideload", zip_path]))
    elif choice == '2':
        print(run_adb(["shell", "recovery", "--wipe_data"]))
    elif choice == '3':
        print(run_adb(["shell", "recovery", "--wipe_cache"]))
    elif choice == '4':
        print(run_adb(["reboot"]))
