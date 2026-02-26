"""
Mikayla Settles-Chambers
CMSC 111
Spring 2026
Assignment 2 Week 5 (Password Length Check))
"""
# This program checks if a password is at least 10 characters long.
# It demonstrates functions, conditional logic, user input, and the len() function.

# Function to check password length
def check_password_length(password):
    
    # This function takes a password as a parameter. It checks whether the password is at least 10 characters long.
    
    # len() counts the number of characters in the string
    if len(password) >= 10:
        print("Password accepted. It meets the minimum length requirement.")
    else:
        print("Password too short. It must be at least 10 characters long.")


# Main function to run the program
def main():
    
    #The main function organizes the program. It asks the user for input and calls the password checking function.
    
    # Prompt user to enter a password
    password = input("Enter a password: ")

    # Call the function to evaluate the password
    check_password_length(password)


# Ensures the program runs only when executed directly
if __name__ == "__main__":
    main()