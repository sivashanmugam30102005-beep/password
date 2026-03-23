def check_password(password):
    if len(password) < 8:
        print("Strong Password")
    else:
        print("Weak Password")
check_password("Siva@30102005")