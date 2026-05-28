def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    return a/b

try:
    num1 = float(input("Enter Number 1 : "))
    num2 = float(input("Enter Number 2 : "))
    print("Choose Operator")
    operator = input("+,-,*,/ : ")
    if operator == '+':
        print(add(num1,num2))
    elif operator == '-':
        print(subtract(num1,num2))
    elif operator == '*':
        print(multiply(num1,num2)) 
    elif operator == '/' :
        print(division(num1,num2))
except ValueError:
    print("It is Not a Number")
except ZeroDivisionError:
    print("Number Cannot be Divided by Zero")
    


