number = 5

if (type(number) is int):
    print("True")
else:
    print("False")

number = 5.5

if (type(number) is not float):
    print("True")
else:
    print("False")

number = 50

number2 = 50

if (number is number2):
    print("Both num1 and num2 have same identities")

number2 = 30

if (number is not number2):
    print("Nope num1 and num 2 are not the same values!!!")