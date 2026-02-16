import random
import string

try:
    import pyperclip   # For clipboard support
except ImportError:
    pyperclip = None


# -----------------------
# Get Valid Length
# -----------------------
def get_password_length():
    while True:
        try:
            length = int(input("Enter password length (4 - 128): "))
            if 4 <= length <= 128:
                return length
            else:
                print("Length must be between 4 and 128.")
        except ValueError:
            print("Invalid input. Please enter a number.")


# -----------------------
# Generate Password
# -----------------------
def generate_password(length, use_letters, use_numbers, use_symbols, exclude_chars):
    characters = ""

    if use_letters:
        characters += string.ascii_letters
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    # Remove excluded characters
    for char in exclude_chars:
        characters = characters.replace(char, "")

    if not characters:
        return None

    # Ensure strong password (at least one of each selected type)
    password = []

    if use_letters:
        password.append(random.choice(string.ascii_letters))
    if use_numbers:
        password.append(random.choice(string.digits))
    if use_symbols:
        password.append(random.choice(string.punctuation))

    while len(password) < length:
        password.append(random.choice(characters))

    random.shuffle(password)
    return ''.join(password)


# -----------------------
# Main Program
# -----------------------
def main():
    print("=== Random Password Generator ===")

    length = get_password_length()

    use_letters = input("Include letters? (y/n): ").lower() == 'y'
    use_numbers = input("Include numbers? (y/n): ").lower() == 'y'
    use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

    if not (use_letters or use_numbers or use_symbols):
        print("You must select at least one character type!")
        return

    exclude_chars = input("Enter characters to exclude (optional): ")

    password = generate_password(length, use_letters, use_numbers, use_symbols, exclude_chars)

    if password:
        print("\nGenerated Password:", password)

        if pyperclip:
            copy = input("Copy to clipboard? (y/n): ").lower()
            if copy == 'y':
                pyperclip.copy(password)
                print("Password copied to clipboard!")
        else:
            print("(Install 'pyperclip' for clipboard support)")
    else:
        print("Error generating password.")


if __name__ == "__main__":
    main()
