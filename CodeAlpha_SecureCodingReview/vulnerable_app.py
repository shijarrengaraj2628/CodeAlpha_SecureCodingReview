users = {
    "admin": "admin123",
    "user": "password123"
}

username = input("Enter Username: ")
password = input("Enter Password: ")

if username in users and users[username] == password:
    print("Login Successful")
else:
    print("Invalid Credentials")