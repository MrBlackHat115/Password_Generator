import string              # Provides string constants like punctuation and letters
import secrets             # Used for cryptographically secure random choices
import time                # Allows delays using sleep()

# Store special characters once so all functions can use it
special_chars = string.punctuation   # All special characters (!@#$%^&*, etc.)

def user_input():
    """
    Displays instructions and gets a password from the user.
    Returns the entered password.
    """

    # Display welcome message
    print("Welcome, Type a password and we'll help you strengthen it")

    # Pause for readability
    time.sleep(2)

    # Explain program purpose
    print("If your password is weak, we will suggest a strong one for you")

    # Pause again
    time.sleep(2)

    # Display password requirements
    print(
        "Requirements for a strong password are:\n"
        "1. At least 12 characters long\n"
        "2. At least one special character\n"
        "3. No personal information\n"
        "4. At least one uppercase letter\n"
        "5. At least one lowercase letter\n"
        "6. At least one number"
    )

    # Pause before user input
    time.sleep(2)

    # Ask the user to enter a password (input returns a string)
    Password = input("Enter Password here: ")

    # Return the entered password to the calling code
    return Password


def password_testing(Password):
    """
    Tests the strength of the password and returns a result string.
    """

    # Check if password contains at least one special character
    has_special_char = any(char in special_chars for char in Password)

    # Check if password contains at least one digit
    has_digit = any(char.isdigit() for char in Password)

    # Store the length of the password
    password_length = len(Password)

    # Strong password: length 12+, special character, and digit
    if password_length >= 12 and has_special_char and has_digit:
        return "Strong Password"

    # Moderate password: long enough but missing special character
    elif password_length >= 12 and not has_special_char and has_digit:
        return "Moderate Password: please add at least one special character"

    # Moderate password: long enough but missing number
    elif password_length >= 12 and has_special_char and not has_digit:
        return "Moderate Password: please add at least one number"

    # Weak password: too short or missing multiple requirements
    else:
        return "Weak Password"


def password_generator():
    """
    Generates a secure random password.
    """

    # Store all uppercase and lowercase letters
    letters = string.ascii_letters

    # Store all numeric digits
    digits = string.digits

    # Store all special characters
    special = string.punctuation

    # Generate a secure 12-character password using secrets
    password = "".join(
        secrets.choice(letters + digits + special) for _ in range(12)
    )

    # Return the generated password
    return password


# ---------------- MAIN PROGRAM LOOP ---------------- #

# Loop runs until user exits or creates a strong password
while True:

    # Get a password from the user
    Password = user_input()

    # Test the entered password
    result = password_testing(Password)

    # Display the result of the password test
    print("\nPassword Result:", result)

    # If password is strong, end the program
    if result == "Strong Password":
        print("Great job! Your password is secure.")
        break

    # Ask if the user wants help generating a password
    help_choice = input(
        "Would you like us to suggest a strong password? (yes/no): "
    ).lower()

    # If user wants help, generate and display a password
    if help_choice == "yes":
        print("Generated Strong Password:", password_generator())
        break

    # Ask user if they want to try entering another password
    retry = input("Would you like to try entering another password? (yes/no): ").lower()

    # If user does not want to retry, exit the program
    if retry != "yes":
        print("Exiting program. Stay safe!")
        break

        break
