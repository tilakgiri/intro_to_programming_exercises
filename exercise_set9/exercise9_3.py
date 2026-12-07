from functions import magazine_serial_check
code = input("Give an ISSN-serial:\n")

result = magazine_serial_check(code)

if result:
    print("Valid ISSN.")
else:
    print("Incorrect ISSN.")


