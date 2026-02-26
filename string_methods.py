"""
Mikayla Settles-Chambers
CMSC 111
Spring 2026
Assignment 3 Week 5 (String Methods)
"""
# This program demonstrates string analysis and modification using Python's built-in string methods.

def process_strings():
    """
    This function performs two operations:
    1. Counts how many times 'is' appears in a sentence.
    2. Replaces the word 'old' with 'new' in another sentence.
    """

    # First string for analysis
    phrase = "This is a simple test"

    # Count how many times 'is' appears
    total_matches = phrase.count("is")

    # Display result
    print('The substring "is" appears', total_matches, "times.")

    print()  # Blank line for cleaner output

    # Second string for modification
    example_sentence = "This is a old example."

    # Create a modified version of the sentence
    revised_sentence = example_sentence.replace("old", "new")

    # Display updated sentence
    print("Updated sentence:")
    print(revised_sentence)


def main():
    """
    Entry point of the program.
    Calls the function that processes both strings.
    """
    process_strings()


if __name__ == "__main__":
    main()