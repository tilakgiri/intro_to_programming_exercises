from functions import count_seconds

hour = input("Give hours:\n")
hour = int(hour)
minute = input("Give minutes:\n")
minute = int(minute)
second = input("Give seconds:\n")
second = int(second)

total_seconds = count_seconds(hour, minute, second)

print(f"{total_seconds} seconds in total.")