import os
import subprocess

PC_FOLDER = PC_FOLDER = "C:\\Users\\mdtah\\Music"      # Change to your PC music folder
PHONE_FOLDER = "/sdcard/Music"                # Your folder on the phone

def get_phone_files():
    result = subprocess.run(["adb", "shell", f"ls \"{PHONE_FOLDER}\""], capture_output=True, text=True)
    if result.returncode != 0:
        print("Failed to access phone folder.")
        return set()
    return set(result.stdout.strip().split("\n"))

def get_pc_files():
    try:
        return set(os.listdir(PC_FOLDER))
    except FileNotFoundError:
        print("PC music folder not found.")
        return set()

def sync_pc_to_phone(pc_files, phone_files):
    for file in pc_files - phone_files:
        src = os.path.join(PC_FOLDER, file)
        dst = f"{PHONE_FOLDER}/{file}"
        print(f"[PC → Phone] Pushing: {file}")
        subprocess.run(["adb", "push", src, dst])

def sync_phone_to_pc(pc_files, phone_files):
    for file in phone_files - pc_files:
        src = f"{PHONE_FOLDER}/{file}"
        dst = os.path.join(PC_FOLDER, file)
        print(f"[Phone → PC] Pulling: {file}")
        subprocess.run(["adb", "pull", src, dst])

def main():
    print("📁 Scanning folders...")
    pc_files = get_pc_files()
    phone_files = get_phone_files()

    print(f"💻 PC files: {len(pc_files)} | 📱 Phone files: {len(phone_files)}")

    sync_pc_to_phone(pc_files, phone_files)
    sync_phone_to_pc(pc_files, phone_files)

    print("✅ Sync complete.")

if __name__ == "__main__":
    main()
