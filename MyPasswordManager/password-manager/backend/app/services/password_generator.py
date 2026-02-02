from random import choice, randint
import string

def generate_password(length=12, use_special_chars=True):
    """Generate a random password."""
    if length < 6:
        raise ValueError("Password length should be at least 6 characters.")

    characters = string.ascii_letters + string.digits
    if use_special_chars:
        characters += string.punctuation

    password = ''.join(choice(characters) for _ in range(length))
    return password

def generate_multiple_passwords(count=1, length=12, use_special_chars=True):
    """Generate multiple random passwords."""
    return [generate_password(length, use_special_chars) for _ in range(count)]