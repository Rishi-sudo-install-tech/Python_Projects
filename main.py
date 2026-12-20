import json
import datetime
from pathlib import Path

DATA_FILE = Path("data.json")

def load_data(DATA_FILE):
    if DATA_FILE.exists() == True:
        with open(DATA_FILE, "r") as f:
            return json.load(f , encoding="utf-8")
    elif DATA_FILE.exists() == False: return {}

def save_data():
    if DATA_FILE.exists() == True:
        with open(DATA_FILE, "w") as f:
           return json.dump(data, f , indent=4 , ensure_ascii=False)
    else: return {}

data = load_data(DATA_FILE)
print(data)
print(f"Hello User")
choice = input("Choose an Option(1-2)[Log Score , exit]:").strip().lower()
print(choice)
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
    print(input)
    print("score logged successfully")


