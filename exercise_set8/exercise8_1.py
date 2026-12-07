# importing necessary modules for the program
from colorama import Fore, Style
import datetime

# importing current year
current_year = datetime.datetime.now().year

# initializing an array to store ages later
ages = []

# loop that asks birth year 5 times
# and store the year into array
for a in range(5):
    a +=1
    input_age = input(f"Give the birth year of person {a}:\n")
    input_age = int(input_age)
    # finding out age from this formula
    age = current_year - input_age
    ages.append(age)

# this loop checks all age inside ages
# and divides them into two categories
for age in ages:
    if  125 > age > 0:
        print(Fore.GREEN + f"{age} years old, age OK!")
    else:
        print(Fore.RED + f"{age} years old, incorrect age.")

print(Style.RESET_ALL + "All done!")


# no AI was used to write this code.