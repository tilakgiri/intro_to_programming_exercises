# exercise 10_1 function
def the_file_handler(file):
    file_handle = open(file, "r")
    content = file_handle.read()
    result = content.split("\n")
    file_handle.close()
    return result

# exercise 10_2 functions
def guestbook_read(file):
    file_handle = open(file, "r")
    content = file_handle.read()
    results = content.split("\n")
    for result in results:
        print(result)
    file_handle.close()
def guestbook_write(file):
    file_handle = open(file, "a")
    new_line = input("Write a new message:\n")
    file_handle.write(f"{new_line}\n")
    file_handle.close()