'''
Dictionary 
'''
# store values in key pair 
# key cannot be duplicate 
# From python 3.7 dictionary become ordered. earlier it was unordered 

example_dictionary = {
    "name": "Example",
    "age": 24
}

print(example_dictionary, type(example_dictionary))
print(example_dictionary["name"])
print(example_dictionary.get("name"))

# Dictionary length
print(len(example_dictionary))

constructor_dictionary = dict(name = "Jeevan", age = 26)

int_dict = {
    1: "Jeevan",
    2: "Tiwari"
}

# To get keys and values of dictionary 
keys = example_dictionary.keys()
values = example_dictionary.values()
print(keys, values)
example_dictionary["isEligibleForVote"] = True
print(keys, values)

# Get all items 
items = example_dictionary.items() 

# updating dictionary
constructor_dictionary["marks"] = [25, 25, 36, 50]
constructor_dictionary.update({"isEligible": False, "nothing": True})

print(constructor_dictionary)

# Removing items from dictionary
constructor_dictionary.pop("nothing")
print("Dictionary after deletion", constructor_dictionary)
constructor_dictionary.popitem() # last index remove 
print("Dictionary after deletion", constructor_dictionary)

#constructor_dictionary.clear() 


# Iterating over dictionary
for key in constructor_dictionary.keys():
    print(key, constructor_dictionary[key])

for value in constructor_dictionary.values():
    print(value) 


for (key, value) in constructor_dictionary.items(): 
    print(key, value)

# copy dictionary
copy_dictionary = constructor_dictionary.copy()


# Nested dictionary
nested_dictionary = {
    "employeeDetails": {
        "name": {
            "first_name": "",
            "last_name": ""
        }, 
        "position": "Software developer"
    },
    "company": "XYZ"
}


print("Employee details", nested_dictionary["employeeDetails"]["name"])

    