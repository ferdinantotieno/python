# list are mutable
# represented using square brackets[]

cars=["Honda","Subaru","Surf","BMW","Toyota","Nissan","V8"]
print(cars)
# acessing a single item on the list using there index
print(cars[1])
print(cars[5])
print(cars[3])
# slicing
print(cars[1:3])
print(cars[3:6])
print(cars[1:5])
print(cars[2:])
# adding items im a list-mutable
cars.append("RangeRover")
print(cars)
cars.append("Ferrari")
print(cars)
# inserting items at a specific index
cars.insert(2,"Lamborgini")
print(cars)
cars.insert(4,"mercidesbenz")
print(cars)