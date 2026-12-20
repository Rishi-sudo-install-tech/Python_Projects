import json
import datetime
from pathlib import Path

data_file = Path("data.json")
def load_data():
        try:
            with open(data_file, "r") as f:
                return json.load(f , encoding="utf-8")
        except (json.JSONDecodeError, FileNotFoundError):
            return {}
def save_data(data):
    with open(data_file, "w") as f:
        json.dump(data, f, indent=4)

print(f"Hello User")
choice = input("Choose an Option(1-2)[Log Score , exit]:").strip().lower()
print(choice)

data = load_data()
if choice == "1":
    choice2 = (
        input("Choose Which Score to Log?(1-3)[zetmac , euler ,dsa]:").strip().lower()
    )
    print(f"You chose : {choice2}")
elif choice == "2":
    print("Exiting the program...")
    exit()

else:
    print("Invalid Choice")

if choice == "1" and choice2 == "1":
    input = input(f'Enter your score for zetmac: ')
    add_score = input
    print(add_score)
    print("score logged successfully")


