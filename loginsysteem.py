# Login and Register System using Functions and Loop


users = {}

def register():
    username = input("Enter new username: ")

    if username in users:
        print("Username already exists! Try another one.")
    else:
        password = input("Enter new password: ")
        if   len(password) >= 8 :
            has_password = True
        for char in password:
            if char.isupper():
                has_upper = True
            elif char.islower():
                has_lower = True
            elif char.isdigit():
                has_digit = True
            else :
                has_special = True
            if has_password and has_upper and has_lower and has_digit and has_special:
                print(f' wow!!! the password is created successfully ')
                
            else :
                print(f'password is not created ')
                print(f'Password must 8 characters long ')
                print(f'Contain an uppercase letter ')
                print(f'Contain a lowercase letter ')
                print(f'Contain a digit ')
                print(f'Contain a special character ')

        else :
            print(f'the password is not created ')
            print(f'the password must contain 8 characters long ')
            print(f'the password must contain upppercase ')
            print(f'the password must contain lowercaser ')
            print(f'the password must contain special characters ')

        users[username] = password
        print("Registration Successful!")


def login():
    username = input("Enter username: ")
    password = input("Enter password: ")


    if username in users:
        if users[username] == password:
            print(f'Login Successful! Welcome {username} ' )
        else:
            print("Incorrect Password!")
    else:
        print("Username not found!")


while True:
    print(f' LOGIN & REGISTER SYSTEM ')
    print(f'1. Register')
    print(f'2. Login')
    print(f'3. Exit')

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        register()

    elif choice == "2":
        login()

    elif choice == "3":
        print("Thank you for using the system.")
        break

    else:
        print("Invalid Choice! Please try again.")