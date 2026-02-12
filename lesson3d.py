# logical operators
marks=float(input("enter your marks:"))
if marks >=0 and marks<=20:
    print("failed")
elif marks>=21 and marks<=40:
    print("below average")
elif marks>=41 and marks<=50:
    print("above average")
elif marks>=51 and marks<=70:
    print("passed")
elif marks>=71 and marks<=100:
    print("Exellent")
else:
    print("invalid marks")