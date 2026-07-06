# Login and Register System using Functions, Loop and File Handling

FILE_NAME = "users.txt"



def register():
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    # Check if username already exists
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                user, pwd = line.strip().split(",")
                if user == username:
                    print("Username already exists!\n")
                    return
    except FileNotFoundError:
        pass

  
    with open(FILE_NAME, "a") as file:
        file.write(username + "," + password + "\n")

    print("Registration Successful!\n")


def login():
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                user, pwd = line.strip().split(",")

                if user == username:
                    if pwd == password:
                        print(f"\nLogin Successful! Welcome {username}\n")
                        return
                    else:
                        print("\nIncorrect Password!\n")
                        return

        print("\nUsername not found!\n")

    except FileNotFoundError:
        print("\nNo users registered yet.\n")


def main():

    while True:
        print("========== LOGIN SYSTEM ==========")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register()

        elif choice == "2":
            login()

        elif choice == "3":
            print("Thank you!")
            break

        else:
            print("Invalid Choice!\n")


main()