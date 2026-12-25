import hashlib
import os

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


print("=" * 45)
print("       RK CYBER SECURITY")
print("       FILE INTEGRITY CHECKER")
print("=" * 45)

file_path = input("Enter file path: ").strip().strip('"')

if not os.path.isfile(file_path):
    print("Error: File not found!")

else:
    current_hash = calculate_hash(file_path)

    print("\nCurrent SHA-256 Hash:")
    print(current_hash)

    saved_hash = input(
        "\nPaste previously saved hash: "
    ).strip().lower()

    if current_hash == saved_hash:
        print("\nRESULT: File is unchanged.")
    else:
        print("\nRESULT: File has changed or hash does not match.")

print("\nIntegrity check completed.")
