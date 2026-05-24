import random
import json

with open("collection.json", "r") as f:
    dati = json.load(f)

for elemento in dati["numeri"]:
    print(elemento["dice"])


def roll():

    while True:
        
        print('What you wanna do? \nPress 1 to roll the dice. \nPress 2 to leave the game. \nPress 3 to cancel all your saved numbers.')

        try:
            choice = int(input('What you wanna do? (1, 2, 3): '))
        except ValueError:
            print('It has to be a number!')
            continue

        if choice == 2:
            print('Thanks for playing!')
            break

        elif choice == 1:
            random_number = random.randint(1, 6)
            print(f'Your number is: {random_number}')
            dati["numeri"].append({"dice": random_number})
            with open("collection.json", "w") as f:
                json.dump(dati, f, indent=4, ensure_ascii=False)
            for elemento in dati["numeri"]:
                print(elemento["dice"])
        
        elif choice == 3:
            break

        else:
            print('Invalid choice!')

    return choice


def delete(choice):
    if choice == 3:
        dati["numeri"] = []
        with open("collection.json", "w") as f:
            json.dump(dati, f, indent=4, ensure_ascii=False)
        print("Numeri cancellati!")


while True:
    scelta = roll()
    delete(scelta)
    if scelta == 2:
        break