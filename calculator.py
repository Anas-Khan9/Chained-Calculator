num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))

operation = input("Choose any operation; +,-,/,*: ")

if operation == "+" :
    output = num1 + num2
if operation == "-" :
    output = num1 - num2
if operation == "*" :
    output = num1 * num2
if operation == "/" :
    output = num1 / num2
print(output)

condition = input("Do you want to calculate another number; Yes or No: ")
if condition == "Yes":
    num3 = int(input("Enter num3: "))
    Operation = input("Choose any operation; +,-,/,*: ")
    



    if Operation == "+":
        result = output + num3
    if Operation == "-":
        result = output - num3
    if Operation == "*":
        result = output * num3
    if Operation == "/":
        result = output / num3
    

    print(result) 
    
print("End")

    
    
