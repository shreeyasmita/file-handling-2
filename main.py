import os
from datetime import datetime

JOURNAL_DIR = "journal_entries"

def ensure_directory():
    if not os.path.exists(JOURNAL_DIR):
        os.makedirs(JOURNAL_DIR)

def create_entry():
    ensure_directory()
    content = input("Write your journal entry:\n")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{JOURNAL_DIR}/entry_{timestamp}.txt"
    with open(filename, "w") as file:
        file.write(content)
    print(f"Entry saved as {filename}")

def list_entries():
    ensure_directory()
    files = os.listdir(JOURNAL_DIR)
    if not files:
        print("No entries found.")
    else:
        for file in files:
            print(file)

def read_entry():
    filename = input("Enter filename to read: ")
    try:
        with open(f"{JOURNAL_DIR}/{filename}", "r") as file:
            print("\n--- Entry Content ---")
            print(file.read())
    except FileNotFoundError:
        print("Entry not found.")

def update_entry():
    filename = input("Enter filename to update: ")
    try:
        with open(f"{JOURNAL_DIR}/{filename}", "a") as file:
            new_content = input("Add more to your entry:\n")
            file.write("\n" + new_content)
        print("Entry updated.")
    except FileNotFoundError:
        print("Entry not found.")

def delete_entry():
    filename = input("Enter filename to delete: ")
    try:
        os.remove(f"{JOURNAL_DIR}/{filename}")
        print("Entry deleted.")
    except FileNotFoundError:
        print("Entry not found.")

def menu():
    while True:
        print("\n📘 Journal Menu:")
        print("1. Create Entry")
        print("2. List Entries")
        print("3. Read Entry")
        print("4. Update Entry")
        print("5. Delete Entry")
        print("6. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            create_entry()
        elif choice == "2":
            list_entries()
        elif choice == "3":
            read_entry()
        elif choice == "4":
            update_entry()
        elif choice == "5":
            delete_entry()
        elif choice == "6":
            break
        else:
            print("Invalid choice.")

menu()