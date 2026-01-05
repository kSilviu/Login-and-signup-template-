def signup():
    print("Make a new account!")
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    with open('database.txt', 'a') as f:
        f.write(f"{username}:{password}\n")

    print("Account created.\n")
    return login()

def login():
    print("Log into your account!")
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    try:
        with open('database.txt', 'r') as f:
            lines = f.readlines()
            for line in lines:
                if line.strip() == f"{username}:{password}":
                    print("Logged in!\n")
                    return username
    except FileNotFoundError:
        print("Account file not found.")
        exit()

    print("Invalid credentials. Exiting...")
    exit()
