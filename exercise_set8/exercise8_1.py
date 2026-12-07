from colorama import Fore, Style
import datetime

current_year = datetime.datetime.now().year

ages = []

for a in range(5):
    a +=1
    input_age = input(f"Give the birth year of person {a}:\n")
    input_age = int(input_age)
    ages.append(input_age)

for age in ages:
    if  125 > age > 0:
        print(Fore.GREEN + f"{age} years old, age OK!")
    else:
        print(Fore.RED + f"{age} years old, incorrect age.")

print(Style.RESET_ALL + "All done!")
