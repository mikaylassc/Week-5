"""
Mikayla Settles-Chambers
CMSC 111
Spring 2026
Assignment 4 Week 5 (Regex)
"""
# This program demonstrates practical use of regular expressions (regex) to extract structured phone numbers and validate email input.

import re

def extract_phone_numbers(text):
    """
    Searches a block of text for phone numbers formatted as:
    XXX-XXX-XXXX
    Returns a list of all valid matches found.
    """

    # Pattern for exactly: 3 digits - 3 digits - 4 digits
    pattern = r"\d{3}-\d{3}-\d{4}"

    # Extract all matching phone numbers
    results = re.findall(pattern, text)

    print("Phone numbers found:", results)
    return results


def is_valid_email(email):
    """
    Validates an email address using a regex pattern.

    Requirements:
    - At least one character before @
    - Exactly one @
    - Valid domain name
    - Ends in a dot extension (2–6 letters)
    """

    email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,6}$"

    # fullmatch ensures entire string matches the pattern
    if re.fullmatch(email_pattern, email):
        return True
    return False


def main():
    
    # Executes both regex tasks.
    
    # Personalized text block instead of copying structure
    contact_notes = (
        "Emergency contact: 123-456-7890.\n"
        "Backup number: 987-654-3210.\n"
        "Main office line: 555-111-2222.\n"
        "Incorrect format example: 1234567890."
    )

    # Task 1: Extract phone numbers
    extract_phone_numbers(contact_notes)

    print("\n--- Email Validation ---")

    # Task 2: Email validation
    user_input = input("Please enter your email address: ")

    if is_valid_email(user_input):
        print("Valid email address.")
    else:
        print("Invalid email address.")


if __name__ == "__main__":
    main()