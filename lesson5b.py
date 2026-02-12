# functions with parameters
def greet(name):
    print("Hi",name)
    print("Goodmorning",name)
    print("Goodbye",name,"let's meet tommorrow")

greet("Joe")
greet("Ferdinant")
greet("Gift")

def add(num1,num2):
    sum=num1+num2
    print("The sum is",sum)
add(num1=80,num2=20)
add(num1=70,num2=40)
add(num1=10,num2=20)

def subtraction(num1,num2):
     subtraction=num1-num2
     print("The subtraction is",subtraction)
subtraction(num1=60,num2=49)

def multiplication(num1,num2):
    multiplication=num1*num2
    print("The multiplication is",multiplication)
multiplication(num1=45,num2=39)

def division (num1,num2):
    division=num1/num2
    print("The division is",division)
division(num1=79,num2=32)

def modulus(num1,num2):
    modulus=num1%num2
    print("The modulus is",modulus)
modulus(num1=57,num2=32)

def simpleintrest(principle,rate,time):
    simpleintrest=principle*rate*time/100
    print("The simpleintrest is",simpleintrest)
simpleintrest(principle=30000000,rate=34,time=7)

def areaoftriangle(base,height):
    areaoftriangle=1/2*base*height
    print("The area of triangle is",areaoftriangle)
areaoftriangle(base=56,height=21)

def areaofsquare(length):
    areaofsquare=length*length
    print("The area of square is",areaofsquare)
areaofsquare(length=8)

def floordivision(num1,num2):
    floordivision=num1//num2
    print("The floordivision is",floordivision)
floordivision(num1=44,num2=24)

def bodymassindex(weight,height):
    bodymassindex=weight/(height*height)
    print("This is the BMI",bodymassindex)
bodymassindex(20,30)