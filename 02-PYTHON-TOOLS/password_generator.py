import secrets
import string

print("=" * 40)
print("   RK CYBER SECURITY")
print("   PASSWORD GENERATOR")
print("=" * 40)

try:
    length = int(input("Enter password length (minimum 12): "))

    if length < 12:
        print("Please choose at least 12 characters.")

    else:
        characters = (
            string.ascii_letters
            + string.digits
            + string.punctuation
        )

        password = "".join(
            secrets.choice(characters)
            for _ in range(length)
        )

        print("\nYour Generated Password:")
        print(password)

        print("\nKeep your password private!")

except ValueError:
    print("Please enter a valid number.")
