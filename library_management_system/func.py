import os,json
# from ..database import credentials

# terminal clear 
def clear():
    if os.name == "nt":
        os.system("cls") # for windows
    else:
        os.system("clear") # for mac and linux

# main menu 
def main_menu():
    user_choice = input("""#####LIBRARY MANAGEMENT SYSTEM
          [1] SHOW BOOKS
          [2] ISSUE BOOKS
          [3] ADD BOOKS
          [4] RETURN BOOKS
          [5] EXIT
          
          ENTER YOUR CHOICE :""")
    return user_choice

# Authenticating user are valid customer or not 
def authenticate():
    username = input("Enter your username :")
    password = input("Enter your password :")
    pass

# Loading json data 
def load_json():
    with open("credentials.json", "r") as f:
        data = json.load(f)
        print(type(data))

load_json()

    