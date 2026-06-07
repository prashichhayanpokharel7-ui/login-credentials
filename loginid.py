
Username= "admin"
pwd= "1234"
login=input("Enter your login ID: ")
password=input("Enter your password: ")
if login== Username and password== pwd:
    print("Login successful")
elif login!= Username and password== pwd:
    print("Invalid login ID")    
else:
    print("Login failed")