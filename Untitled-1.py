def add(a,b):
    return a+b
def subtract (a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b == 0:
        return "Error: Division by zero"
    return a/b
choice=int(input("Enter your choice (1 for add, 2 for subtract, 3 for multiply, 4 for divide): "))
try:
    num1=float(input("enter first number:"))
    num2=float(input("enter second number:"))
    if choice==1:
        print("reult:",add(num1,num2))
    elif choice==2:
        print("result:",subtract(num1,num2))
    elif choice==3:
        print("result:",multiply(num1,num2))    
    elif choice==4:
        print("result:",divide(num1,num2))
    else:    
        print("Invalid choice")
except ValueError:
    print("invalid input. Please enter numeric values.")
    3
    