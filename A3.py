def Addition(A,B):
    return A + B
def Subtraction(A,B):
    return A - B
def Multiplication(A,B):
    return A * B
def Division(A,B):
    return A / B

print("1.Addition\n2.Subtraction\n3.Multiplication\n4.Division")
Choice = int(input("Enter your choice: "))

A = input("Enter the first number: ")
B = input("Enter the second number: ")

if Choice == 1:
    print(Addition(float(A),float(B)))
elif Choice == 2:
    print(Subtraction(float(A),float(B)))
elif Choice == 3:
    print(Multiplication(float(A),float(B)))
elif Choice == 4:
    print(Division(float(A),float(B)))
else:
    print("Invalid input")
