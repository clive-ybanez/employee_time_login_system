
import os
from datetime import datetime

LOG_FILE = "time_history.txt"

def log_action(name, action):
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S") 
    
    with open(LOG_FILE, "a") as f:
        f.write(f"{name:<15} | {action:<10} | {time_now}\n")
    print(f"\n {name} {action} at {time_now}")

def has_logged_in_before(name):
    if not os.path.exists(LOG_FILE):
        return False  
    with open(LOG_FILE, "r") as f:
        for line in f:
            if name.lower() in line.lower() and "Logged in" in line:
                return True
    return False

def show_personal_history(name):
    if not os.path.exists(LOG_FILE):
        print("No history yet!")
        return

    print(f"\n============= {name}'s PERSONAL HISTORY ==============")
    print(f"{'Name':<15} | {'Action':<10} | {'Date & Time'}")
    print("-" * 50)

    found = False
    with open(LOG_FILE, "r") as f:
        for line in f:
            if line.lower().startswith(name.lower()):
                print(line.strip())
                found = True

    if not found:
        print(f"No history found for {name}.")
    print("==================================================")

def main():
    while True:
        print()
        print("=======================================")
        print("===== Employee Time Login System ======")
        print("1: Log-in ")
        print("2: Log-out ")
        print("3: Show My History")
        print("4: Exit")
        print("=======================================")

        choice = input(" Choose 1-4: ").strip()

        if choice == "1":
            name = input("Enter your name: ").strip().title()
            if name:
                log_action(name, "Logged in")
            else:
                print("Please type your name.")

        elif choice == "2":
            name = input("Enter your name: ").strip().title()
            if name:
                if has_logged_in_before(name):
                    log_action(name, "Logged out")
                else:
                    print(f"\n {name}, you’ve never logged in before!")
            else:
                print("Please type your name.")

        elif choice == "3":
            name = input("Enter your name to view your history: ").strip().title()
            if name:
                show_personal_history(name)
            else:
                print("Please type your name.")

        elif choice == "4":
            print("\n Goodbye!")
            break

        else:
            print(" Please choose a number from 1 to 4.")

if __name__ == "__main__":
    main()