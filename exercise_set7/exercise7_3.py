
shopcart = [
 {"name": "Beehive - lamp", "price": 999.9},
 {"name": "Malm - bed", "price": 169.9},
 {"name": "Moomin - mug set", "price": 59.9},
 {"name": "Nemo - divan", "price": 699.9},
 {"name": "Ritz - armchair", "price": 369.9}
]

total_variable = 0

print("Receipt:")

for names in shopcart:
 item_name = names["name"]
 total_variable = total_variable + names["price"]
 print(f" - {item_name}")

total_variable = round(total_variable, 2)
print()
print(f"Total sum: {total_variable} €")

vat_amount = (total_variable * 0.255)/(1+0.255)
vat_amount = round(vat_amount, 2)
print(f"Vat amount: {vat_amount}")

print("Please come again!")