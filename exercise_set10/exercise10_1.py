from functions import the_file_handler


lines = the_file_handler("artists.txt")
print(f"Some of the best selling music albums in history:\n")
for line in lines:
    print(f"-> {line}")

