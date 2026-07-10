attempts = 0
usr = "kunjal"
pwd = "kunjal"

while attempts < 3:
    username = input("Enter the username: ")
    password = input("Enter the password: ")

    if username == usr and password == pwd:
        print("Login successful")
        break
    else:
        print("Invalid credentials")
        attempts += 1 

else:
    print("Too many failed attempts. Try again later")