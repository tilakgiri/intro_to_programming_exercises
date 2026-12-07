# function for exercise 9_1
def show_personal_info():
    print("Bijay Bhattarai")
    print("Chandrauta")
    print("Computer Science Teacher")


# function for exercise 9_2
def count_seconds(hours, minutes, seconds):
    total = (hours * 60 * 60) + (minutes * 60) + seconds
    return total

# function for exercise 9_3
def magazine_serial_check(code):
    correct = True
    dash = code[4]
    code = code.replace(code[4], "")
    count = len(code)

    if dash == "-":
        correct = True
    if count == 8:
        correct = True
    if code.isnumeric():
        correct = True
    else:
        correct = False

    return correct

# function for exercise 9_4
def show_numbered_list(title, people):
    a = 0
    print(f"{title}")
    for person in people:
        a +=1
        print(f"{a}. {person}")

# functions for exercise 9_5
def box_volume(width, height, depth):
    volume = width * height * depth
    volume = round(volume, 2)
    return volume
def ball_volume(radius):
    import math
    volume = (4 * math.pi * math.pow(radius, 3)) / 3
    volume = round(volume, 2)
    return volume
def pipe_volume(radius, length):
    import math
    volume = (math.pi * math.pow(radius, 2)) * length
    volume = round(volume, 2)
    return volume