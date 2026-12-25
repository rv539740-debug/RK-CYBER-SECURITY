import hashlib
import os

print("=" * 40)
print("   RK CYBER SECURITY")
print("   FILE HASH GENERATOR")
print("=" * 40)

file_path = input("Enter file path: ").strip().strip('"')

if not os.path.isfile(file_path):
    print("Error: File not found!")
else:
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    print("\nFile Name:", os.path.basename(file_path))
    print("SHA-256 Hash:")
    print(sha256.hexdigest())

print("\nHash generation completed.")
