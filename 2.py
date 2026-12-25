ammalar = {


    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
    "**": lambda a, b: a ** b,
}



a = float(input("birinchi number:"))
ammal = input("ammal (+,-,*,/,**):")
b = float(input("ikinchi number:"))

if ammal == "/" and b == 0:
    print("0 ga bolib bomid")






if ammal in ammalar:
    print(ammalar[ammal](a, b))
else:
    print("bunqa ammal yoq")


