# definig a function for finding the lcm by using defauilt values
def calculate_lcm(x = 10 , y = 21):
    print("The value of x is",x,"The value of y is",y)
    # find which one is greater
    if x > y:
        greater = x
    else:
        greater = y
    while(True):
        if((greater % x == 0) and (greater % y == 0)):
            lcm = greater
            break
        greater += 1
    return lcm
# driver code
num1 = int(input("Enter first number"))
num2 = int(input("Enter second number"))
print("The lcm of",num1,"and",num2,"is",calculate_lcm(num1,num2))