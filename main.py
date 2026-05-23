import random

def roll():

    while True:

        choice = input('Roll the dice? (y/n): ')

        if choice == 'n':
            print('Thanks for playing!')
            break
        elif choice == 'y':
            random_number = random.randint(1, 6)
            print(f'Your number is: {random_number}')
        else:
            print('Invalid choice!')

        #non utilizziamo il continue perchè, senza la terminologia break il ciclo ripartirebbe comunque, continue sarebbe ridondante 

roll()