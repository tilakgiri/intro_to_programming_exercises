# importing necessary modules
from random import randint
from colorama import Fore, Back, Style

# boolean value to run while loop
# and a random number from random function
run = True
random_number = randint(1,20)

# this interation runs till the user finds correct answer
while run:
    # getting input from the user
    guess = input("Guess the number (1-20):\n")
    guess = int(guess)

    # if guessed number is bigger the text is printed with red background
    if guess > random_number:
        print(Back.RED + "Too High.")
        print(Style.RESET_ALL)
    # if guessed number is smaller the text is printed with blue background
    elif guess < random_number:
        print(Back.BLUE + "Too low.")
        print(Style.RESET_ALL)
    # if guessed number is matches the random number congratulations is printed.
    else:
        print(Back.GREEN + "CONGRATULATIONS!!")
        run = False