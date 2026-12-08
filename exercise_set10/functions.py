# exercise 10_1 function
def the_file_handler(file):
    file_handle = open(file, "r")
    content = file_handle.read()
    result = content.split("\n")
    file_handle.close()
    return result