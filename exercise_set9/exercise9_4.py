from functions import show_numbered_list

people_string = input("Write all participants, saperated by a comma:\n")
people = people_string.split(",")

people = [p.strip() for p in people]

show_numbered_list("Original order:", people)

people = sorted(people)

show_numbered_list("Alphabetic order by first name:", people)

people = [" ".join(reversed(p.split(" "))) for p in people]

show_numbered_list("Alphabetic order by last name:", people)

