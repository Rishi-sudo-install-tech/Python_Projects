import json
import datetime
from pathlib import Path

data_file = Path("data.json")
def load_data():
        try:
            with open(data_file, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {}
def save_data(data):
    with open(data_file, "w") as f:
        json.dump(data, f, indent=4)
def add_entry(data , category ,score , note=""):
    category = category.strip().lower()
    date = datetime.date.today().isoformat()
    data.setdefault(category , []).append({"date": date , "score": score , "note": note})
    save_data(data)

print(f"Hello User")
choice = input("Choose an Option(1-2)[Log Score , exit]:").strip().lower()
print(choice)

if choice == "1":  #Enter , Exit
    choice2 = (
        input("Choose Which Score to Log?(1-3)[zetmac , dsa ,euler]:").strip().lower()
    )
    print(f"You chose : {choice2}") # #
elif choice == "2":
    print("Exiting the program...")
    exit()
else:
    print("Invalid Choice")



if choice == "1" and choice2 == "1":
    input = input(f'Enter your score for zetmac: ')
    add_score_zetmac = input
    print(add_score_zetmac)
    print("score logged successfully")
    add_entry(load_data() , "zetmac" , add_score_zetmac , note="logged_zetmac")

elif choice == "1" and choice2 == "2":
    input = input(f'Enter your score for dsa: ')
    add_score_dsa = input
    print(add_score_dsa)
    print("score logged successfully")
    add_entry(load_data(), "dsa", add_score_dsa, note="logged_dsa")

elif choice == "1" and choice2 == "3":
    input = input(f'Enter your score for euler: ')
    add_score_euler = input
    print(add_score_euler)
    print("score logged successfully")
    add_entry(load_data(), "euler", add_score_euler, note="logged_euler")3


