import random
import json

with open("collection.json", "r") as f:
    dati = json.load(f)

for elemento in dati["numeri"]:
    print(elemento["dice"])



def roll():

    while True:

        choice = input('Roll the dice? (y/n): ')

        if choice == 'n':
            print('Thanks for playing!')
            break

        elif choice == 'y':
            random_number = random.randint(1, 6)
            print(f'Your number is: {random_number}')

            dati["numeri"].append({"dice" : random_number})

            with open("collection.json", "w") as f:
                json.dump(dati, f, indent = 4, ensure_ascii = False)

            with open("collection.json", "r") as f:
                numeri = json.load(f)

            for elemento in numeri["numeri"]:
                print(elemento["dice"])

        else:
            print('Invalid choice!')

        #non utilizziamo il continue perchè, senza la terminologia break il ciclo ripartirebbe comunque, continue sarebbe ridondante 



roll()