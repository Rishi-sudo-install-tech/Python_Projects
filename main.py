import json
import datetime

data = {
"zetamac": [
{ "date": "2026-12-18", "score": 32, "note": "warm-up" }
],
"euler": [
{ "date": "2026-12-18", "score": 1, "note": "Problem 1 - loop version" }
],
"dsa": [
{ "date": "2026-12-18", "score": 1, "note": "Problem 1 - loop version" }
]
}


with open("data.json", "w") as f:
    json.dump(data, f , indent=4)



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


