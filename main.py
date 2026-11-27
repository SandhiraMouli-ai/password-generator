import secrets
import string

def generate_password(length=12):
    if length < 8:
        raise ValueError("Use at least 8 characters")
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(secrets.choice(alphabet) for _ in range(length))

if __name__ == "__main__":
    try:
        length = int(input("Password length (minimum 8): "))
        print("Generated password:", generate_password(length))
    except ValueError as error:
        print("Error:", error)
