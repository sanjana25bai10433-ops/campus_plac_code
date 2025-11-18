# defining the function
def change_dic(dic1):
    dic1["year"] = 2021

    print("dictionary inside function =",dic1)

# driver code
dic1 = {"course":"python essential","Platform":"vityarthi"}

change_dic(dic1)
print("dictionary outside function =",dic1)

# subtraction of two numbers
def sub(num1 , num2):

    return num1 - num2
# driver code 
num1 = int(input("Enter a first number"))
num2 = int(input("Enter a second number"))

print("the subtraction of first number is:",sub(num1,num2))
print("the subtraction of second number is:",sub(num2,num1))
