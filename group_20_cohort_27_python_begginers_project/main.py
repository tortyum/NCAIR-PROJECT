# main.py
# Entry point of the Hangman project. Handles main menu and guest/logged-in flow.

from accounts import User, register_user, login_user, update_account
from game import play_game

def main_menu(guest_user: User):
    """
    Display the main menu for guest users.
    """
    while True:
        print("\\nMain Menu:")
        print("1. Quick Game")
        print("2. Login")
        print("3. Register")
        print("4. Exit")
        choice = input("Select an option: ").strip()
        if choice == "1":
            play_game(guest_user)
        elif choice == "2":
            user = login_user()
            if user:
                logged_in_menu(user)
        elif choice == "3":
            user = register_user()
            if user:
                logged_in_menu(user)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

def logged_in_menu(user: User):
    """
    Display the main menu for logged-in users.
    """
    while True:
        print(f"\\nLogged-in Menu ({user.name}):")
        print("1. Play Game")
        print("2. Logout")
        print("3. Exit")
        choice = input("Select an option: ").strip()
        if choice == "1":
            play_game(user)
        elif choice == "2":
            update_account(user)
            print("Logged out.")
            break
        elif choice == "3":
            update_account(user)
            print("Goodbye!")
            exit()
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    guest_user = User("Guest")
    main_menu(guest_user)
