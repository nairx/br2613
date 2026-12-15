customer = {
    "name":"John",
    "age":21,
    "city":"Miami",
}
# print(customer)

# print(customer["name"])
# print(customer.get("name"))

# print(customer["balance"])
# print(customer.get("balance",0))

# customer["age"] = 24
# print(customer)

# customer["balance"] = 100
# print(customer)

# print(customer.keys())

# print(customer.values())

# print(customer.items())

# for key,value in customer.items():
#     print(key,value)

# customer.pop('age')
# print(customer)

# customer.popitem()
# print(customer)

# customer.clear()
# print(customer)

# customer["state"] = "Florida"
# customer["phone"] = 435454545
# print(customer)

customer.update({"state":"Florida","phone":45454665})
print(customer)