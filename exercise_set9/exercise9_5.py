from exercise_set9.functions import pipe_volume
from functions import box_volume, ball_volume
running = True
while running:
    operation = input("Select the operation (1-3), 0 stops the application:\n")
    if operation == "0":
        print(f"Thank you for using our application!")
        running = False
        break
    elif operation == "1":
        width = input("Give box width:\n")
        width = int(width)
        height = input("Give box height:\n")
        height = int(height)
        depth = input("Give box depth:\n")
        depth = int(depth)

        result = box_volume(width, height, depth)
        print(f"Box volume: {result} m3")
    elif operation == "2":
        radius = input("Give box radius:\n")
        radius = int(radius)

        result = ball_volume(radius)
        print(f"Ball volume: {result} m3")
    elif operation == "3":
        radius = input("Give pipe radius:\n")
        radius = int(radius)
        length = input("Give pipe length:\n")
        length = int(length)

        result = pipe_volume(radius, length)
        print(f"Pipe volume: {result} m3")