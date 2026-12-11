from login import login
from register import register

def main():
    print("===== PYTHON APPLICATION =====")
    print("1. Login")
    print("2. Register")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        login()
    elif choice == "2":
        register()
    else:
        print("Goodbye!")

if __name__ == "__main__":
    main()
