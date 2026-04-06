import manager

def delete_password():
    website = input("Enter the website to delete: ")
    manager.cursor.execute("DELETE FROM passwords WHERE website = ?", (website,))
    manager.conn.commit()
    print(f"Password for '{website}' deleted successfully!")

def main_menu():
    while True:
        print("\n====== Password Manager ======")
        print("1. Add Password")
        print("2. View Passwords")
        print("3. Delete Password")
        print("4. Search Password")
        print("5. Update Password")
        print("6. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            manager.add_password()
        elif choice == "2":
            manager.view_passwords()
        elif choice == "3":
            delete_password()
        elif choice == "4":
            manager.search_password()
        elif choice == "5":
            manager.update_password()
        elif choice == "6":
            print("Exiting Password Manager...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main_menu()