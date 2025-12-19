import string
import secrets
import time

# Store special characters once so all functions can use it
special_chars = string.punctuation


def user_input():
    """
    Displays instructions and gets a password from the user.
    Returns the entered password.
    """
    print("Welcome, Type a password and we'll help you strengthen it")
    time.sleep(2)

    print("If your password is weak, we will suggest a strong one for you")
    time.sleep(2)

    print(
        "Requirements for a strong password are:\n"
        "1. At least 12 characters long\n"
        "2. At least one special character\n"
        "3. No personal information\n"
        "4. At least one uppercase letter\n"
        "5. At least one lowercase letter\n"
        "6. At least one number"
    )
    time.sleep(2)

    # input() already returns a string — no need to wrap it
    Password = input("Enter Password here: ")
    return Password


def password_testing(Password):
    """
    Tests the strength of the password and returns a result string.
    """

    has_special_char = any(char in special_chars for char in Password)
    has_digit = any(char.isdigit() for char in Password)
    password_length = len(Password)

    # Strong password: length + special + digit
    if password_length >= 12 and has_special_char and has_digit:
        return "Strong Password"

    # Moderate: long enough but missing special character
    elif password_length >= 12 and not has_special_char and has_digit:
        return "Moderate Password: please add at least one special character"

    # Moderate: long enough but missing number
    elif password_length >= 12 and has_special_char and not has_digit:
        return "Moderate Password: please add at least one number"

    # Otherwise weak
    else:
        return "Weak Password"

def password_generator():
    """
    Generates a secure random password.
    """
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation

    # Generate a 12-character secure password
    password = "".join(
        secrets.choice(letters + digits + special) for _ in range(12)
    )
    return password


# ---------------- MAIN PROGRAM LOOP ---------------- #

while True:
    # Get password from user
    Password = user_input()

    # Test the password
    result = password_testing(Password)
    print("\nPassword Result:", result)

    # If password is strong, stop the program
    if result == "Strong Password":
        print("Great job! Your password is secure.")
        break

    # Ask user if they want help
    help_choice = input(
        "Would you like us to suggest a strong password? (yes/no): "
    ).lower()

    if help_choice == "yes":
        print("Generated Strong Password:", password_generator())
        break

    # If user does not want help, ask if they want to try again
    retry = input("Would you like to try entering another password? (yes/no): ").lower()

    if retry != "yes":
        print("Exiting program. Stay safe!")
        break