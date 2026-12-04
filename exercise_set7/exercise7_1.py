# created dictionary from exercise instruction
cafe = {
    "name":             "Imaginary Cafe Ltd.",
    "website":          "https://edu.frostbit.fi/sites/cafe/en",
    "categories":       [
        "cafe",
        "tea",
        "lunch",
        "breakfast"
    ],
    "location":         {
        "city":         "Rovaniemi",
        "address":      "Test address 22",
        "zip_code":     "FI-96100"
    }
}

# saving required value in variables
# so that it becomes easy when printing it
cafe_name = cafe["name"]
cafe_address = cafe["location"]["address"]
cafe_zip_code = cafe["location"]["zip_code"]
cafe_city = cafe["location"]["city"]

cafe_website = cafe["website"]
cafe_services = cafe["categories"]

# printing data in required format
print(cafe_name)
print(cafe_address)
print(f"{cafe_zip_code} {cafe_city}\n")

print(cafe_website)
# using join function which was introduced to us in classroom to save items in same line
category = (", ".join(cafe_services))
print(f"Services: {category}")


# no AI has been used to write this code
