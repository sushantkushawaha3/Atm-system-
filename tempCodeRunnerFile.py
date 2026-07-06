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