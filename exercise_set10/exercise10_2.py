from functions import guestbook_read, guestbook_write
response = input("Would you like to read or write into the guestbook? (r/w)\n")

if response == "r":
    guestbook_read("guestbook.txt")
elif response == "w":
    guestbook_write("guestbook.txt")
else:
    print("Please enter either r or w!!!")