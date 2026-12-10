import hashlib
import os

HASH_FILE = "original_hash.txt"


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            for data in iter(lambda: file.read(4096), b""):
                sha256.update(data)

        return sha256.hexdigest()

    except FileNotFoundError:
        print("\n[ERROR] File not found.")
        return None


def check_integrity():

    file_path = input("\nEnter file path to monitor: ")

    current_hash = calculate_hash(file_path)

    if current_hash is None:
        return

    if not os.path.exists(HASH_FILE):

        with open(HASH_FILE, "w") as file:
            file.write(current_hash)

        print("\n[+] Baseline created successfully.")
        return

    with open(HASH_FILE, "r") as file:
        original_hash = file.read()

    print("\nOriginal Hash:", original_hash)
    print("Current Hash: ", current_hash)

    if original_hash == current_hash:
        print("\n[+] STATUS: File is unchanged.")
    else:
        print("\n[!] WARNING: File has been modified!")


def reset_baseline():

    file_path = input("\nEnter file path to update baseline: ")

    current_hash = calculate_hash(file_path)

    if current_hash is None:
        return

    with open(HASH_FILE, "w") as file:
        file.write(current_hash)

    print("\n[+] New baseline saved successfully.")
    print("[+] Current file accepted as original.")


def main():

    while True:

        print("\n" + "=" * 40)
        print("       FILE INTEGRITY CHECKER")
        print("=" * 40)

        print("1. Check File Integrity")
        print("2. Reset File Baseline")
        print("3. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            check_integrity()

        elif choice == "2":
            reset_baseline()

        elif choice == "3":
            print("\nExiting File Integrity Checker.")
            break

        else:
            print("\n[ERROR] Invalid option. Choose 1, 2, or 3.")


main()
