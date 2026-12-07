# vardump was used to visualize data from the API
import var_dump as vd

# this section of code imports the data from the API
# was copied from exercise file
import json
import urllib.request
url = "https://edu.frostbit.fi/api/weather/"
req = urllib.request.Request(url)
raw_data = urllib.request.urlopen(req).read().decode("UTF-8")
weather = json.loads(raw_data)

# I left this here to visualize data whenever I had confusion
# instead of running vardump each time :)
# {
#  "location": "Inari",
#  "snow": 2.4,
#  "rain": 0.3,
#  "wind": 2.1,
#  "area": "lapland"
# }

# there 4 value initialization were suggested in the exercise
smallest_wind = 0
biggest_wind = 0
smallest_city = ""
biggest_city = ""


# these 6 I initialized to use them later by myself

# these variable store total value after adding the wind speed
# that is available from different part of Finland depending on area.
lapland_total = 0
middle_total = 0
south_total = 0
# these variable store how many cities are there in each area
lapland_count = 0
middle_count = 0
south_count = 0


# vd.var_dump(weather)

# running through each city data from dictionary
for city in weather:
    wind_speed = city["wind"]
    area = city["area"]

    # if the wind speed of current city is bigger than the biggest wind stored till now
    # add the new value to the biggest wind
    # and add the city name to the biggest city
    if wind_speed > biggest_wind:
        biggest_wind = wind_speed
        biggest_city = city["location"]

    # these 2 lines were suggested from exercise file
    # this basically checks if the initial value of smallest is 0 or not
    # or if it has been changed already after starting the work
    if wind_speed < smallest_wind or smallest_wind == 0:
        smallest_wind = 999
    # if wind speed of current city is smaller than the stored wind speed
    # just add the new speed to the smallest one
    if wind_speed < smallest_wind:
        smallest_wind = wind_speed
        smallest_city = city["location"]

    # this section of code just basically checks the area and
    # adds the total wind speed into one variable
    if area == "lapland":
        lapland_count += 1
        lapland_total += wind_speed
    if area == "middle":
        middle_count += 1
        middle_total += wind_speed
    if area == "south":
        south_count += 1
        south_total += wind_speed

# here i have calculated the average by dividing total sum and count for each area
# the values are rounded upto 1 digit according to the instructions
lapland_average = lapland_total / lapland_count
lapland_average = round(lapland_average, 1)
middle_average = middle_total / middle_count
middle_average = round(middle_average, 1)
south_average = south_total / south_count
south_average = round(south_average, 1)

# finally printing part :)
print(f"Strongest wind today at location: {biggest_city}, {biggest_wind} m/s")
print(f"Weakest wind today at location: {smallest_city}, {smallest_wind} m/s")
print()
print(f"Average wind Lapland: {lapland_average} m/s")
print(f"Average wind, Middle part of Finland: {middle_average} m/s")
print(f"Average wind, Southern Finland: {south_average} m/s")


# no AI is used to write this code.