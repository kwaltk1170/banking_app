def authenticate_login():
    print("Welcome to the KW&K Credit Union")
    
    number = input("Please enter your 4-digit PIN: ")
    name = input("Please enter your full name: ")

    
    users = {}

    with open('pin_user_data.txt', 'r') as file:

        for line in file:
            key, value = line.strip().split(":", 1)
            users[key.strip()] = value.strip()

    for key, value in users.items():
        if key == number and value == name:
            print("Login Authenticated Correctly")
            break

    return number, name


pin_number, user_name = authenticate_login()
print(f"You used PIN: {pin_number} to login as {user_name}")

