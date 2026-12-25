import getpass
import re

print("=" * 40)
print("   RK CYBER SECURITY")
print("   PASSWORD STRENGTH CHECKER")
print("=" * 40)

password = getpass.getpass("Enter password to check: ")

score = 0

if len(password) >= 8:
    score += 1

if re.search(r"[A-Z]", password):
    score += 1

if re.search(r"[a-z]", password):
    score += 1

if re.search(r"[0-9]", password):
    score += 1

if re.search(r"[^A-Za-z0-9]", password):
    score += 1

print("\nPassword Strength:")

if score <= 2:
    print("WEAK - Use a stronger password.")
elif score <= 4:
    print("MEDIUM - Improve your password.")
else:
    print("STRONG - Good password structure.")

print("\nPassword check completed.")
print("Your password is not saved.")
