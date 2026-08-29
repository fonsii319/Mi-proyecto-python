print("welcome to my python workshop")
print("Please enter your username and password to log in.")

usuario= "moises"
password= "123456"

contador = 0

while contador < 3:
    input_username = input("Username: ")
    input_password = input("Password: ")
    if input_username == usuario and input_password == password:
        print("Login successful!")
        print("Welcome to the workshop, Moises!")
        break
    else:
        print("Invalid username or password.")  
        print("Please try again.")
        contador += 1



