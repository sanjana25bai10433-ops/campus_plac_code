# definig the function to find the lcm by using the default value
def calculate_lcm(x = 10 , y = 21 ):
    print("The value of x is",x ,"The value of y is" ,y)
    # selecting the greater one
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
num1 = int(input("Enter the first number"))
num2 = int(input("Enter the second number"))
# result
print("The lcm of",num1,"and",num2,"is",calculate_lcm(num1,num2))