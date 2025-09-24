import re

import string

Users = {}

# Check the email :

def is_valid_email(email:str) -> bool:
    
    if not email:

        return False

    pattern = r'^[A-Za-z0-9]+[. _]?[A-Za-z0-9]*[@][A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

    return re.match(pattern,email) is not None

# Check the password:

def check_password_policy(pw:str) -> bool:

    if len(pw)<8:
        
        print("Password must have atleast 8 character.")

    if not any(c.islower() for c in pw):
        
        print("Password must include Lowercase.")
    
    if not any(c.isupper() for c in pw):
        
        print(" Password must include Uppercare.")

    if not any(c.isdigit() for c in pw):

        print(" Password must include numerics.")

    if not any( c in string.punctuation for c in pw):

        print(" Password must include Special char.")

    return True

def signup():

    print(" Signup ")

# Step 1: Get the Username:

    Username = input("Enter the Username:").strip()

    if not Username:

        print("Username cannot be empty.")

        return

    if Username in Users:

        print("Username already exists. Try again.")

        return
    
# Step 2: Get the email address:

    Email_id = input("Enter your email: ")

    if not is_valid_email (Email_id):

        print("Enter a valid Email ID.")

        return

# Step 3: Get the password:
    
    while True:

        Password = input("Enter the password: ")

        Reenter_Password = input("Confirm your password: ")

        if Password != Reenter_Password:

            print("Password do not match. Please retry")

            Choice = input("Do you want to retry y/n: ").lower()

            if Choice=="y":

                continue
            
            else:
            
                print("Cancelled")
            
                return
        
    
        if not check_password_policy(Password):

            print("Weak Password. Please try again with a strong Password.")

        break
    
# Step 5: Save the Users Info:
    
    Users[Username] = {"Email_id": Email_id, "Password" : Password}

    print(f"Users {Username} created successfully.")

# Login

def login():

    print("Login")

    Username = input("Enter the Username: ")

    if Username not in Users:

        print("User not Found. Please Sign up")

        return
    
    Password = input("Enter your password: ")

    if Users[Username]["Password"] == Password:

        print(f"Welcome Back,{Username}!")

    else:

        print("Incorrect Password. Try again.")

# Menu

def main():

    while True:

        print("Menu")

        print("1.Signup")

        print("2.Login")

        print("3.Quit")

        choice = input("Enter an option from 1 to 3: ")

        if choice == "1":

            signup()

        elif choice == "2":

            login()

        elif choice =="3":

            print("See you soon!!")

            break

        else:

            print("Invalid option. Please enter a valid option.")

if __name__ == "__main__":

    main()