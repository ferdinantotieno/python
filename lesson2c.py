# dictionary is a collection of key value pairs
person={
    "firstname":"John",
    "lastname":"Doe",
    "age":20,
    "Salary":5000,
    "favorite_colors":["Blue","Green","Yellow"]
}
print(person)
# accecing an item on the dictionary
print(person["age"])
print(person["Salary"])
print(person["favorite_colors"])
print(person["lastname"])
# apdating items on the dictionary
person["age"]=30
print(person)
person["Salary"]=20000
print(person)
person["firstname"]="Ferdinant"
print(person)
# adding items on the dictionary
person["passport"]="ahkj543"
print(person)
person["id-number"]=2056732
print(person)

# delleting an item from the dictionanry
del person["firstname"]
print(person)
del person["age"]
print(person)
del person["lastname"]
print(person)
person["name"]="John Doe"
print(person)
person["hobbies"]=["jumping","dancing","walking"]
print(person)