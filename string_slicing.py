"""
Mikayla Settles-Chambers
CMSC 111
Spring 2026
Assignment 1 Week 5 (String Slicing)
"""
''' 
This program demonstrates string slicing in Python. 
It defines functions that extract characters from a string and reverse a string using slicing techniques.
'''

def extract_characters(text):
    """
    This function takes a string as a parameter
    and returns specific sliced portions of the string.
    """

    # Extract the first 3 characters
    first_three = text[:3]

    # Extract the last 3 characters
    last_three = text[-3:]

    # Extract every second character in the string
    every_second = text[::2]

    # Return all extracted values
    return first_three, last_three, every_second


def reverse_string(text):
    """
    This function takes a string as a parameter and returns the reversed version of the string using slicing.
    """

    # Reverse the string using slicing
    reversed_text = text[::-1]

    return reversed_text


def main():
    """
    Main function that runs the program.
    It asks the user for input and calls the other functions.
    """

    # Ask the user to enter a string
    user_input = input("Enter a string: ")

    # Call the extract_characters function
    first, last, second = extract_characters(user_input)

    # Display the extracted results
    print("\n--- Extracted Portions ---")
    print("First 3 characters:", first)
    print("Last 3 characters:", last)
    print("Every second character:", second)

    # Call the reverse_string function
    reversed_result = reverse_string(user_input)

    # Display the reversed string
    print("\n--- Reversed String ---")
    print("Reversed:", reversed_result)


# Call the main function to execute the program
main()