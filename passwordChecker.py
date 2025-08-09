'''
For password strength, I am using the 8-4 rule, 
8 characters minimum, and the 4 = 1 uppercase letter, 1 lowercase letter, 1 number and 1 special character
'''
import re

class PasswordChecker:
    @staticmethod
    def validate_password(password):
        # Check if the password has at least 8 characters
        if len(password) < 8:
            print("Password should be 8 characters or more")
            return False
        
        if not re.search(r'[A-Z]', password):
            print("Password must contain an uppercase letter")
            return False
        
        if not re.search(r'[a-z]', password):
            print("Password must contain a lowercase letter")
            return False
        
        if not re.search(r'\d', password):
            print("Password must contain at least one digit")
            return False
        
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            print("Password must contain at least one special character")
            return False
        
        return True

# Main program loop
while True:
    # Get password input from the user
    password = input("Enter your password: ")  # Use input() to get a string
    is_valid = PasswordChecker.validate_password(password)  # Call the static method

    if is_valid:
        print("Valid Password.")
        break  # Exit the loop if the password is valid
    else:
        print("Password does not meet requirements.")
    
    # Ask the user if they want to try again
    try_again = input("Do you want to try again? (yes/no): ").strip().lower()
    if try_again != "yes":
        print("OK. Goodbye!")
        break