# python program to find gcd of two numbers
def compute_gcd(num1,num2):

    # choose a samller number
    if num1 > num2:
        smaller = num2
    else:
        smaller = num1
    for i in range (1 , smaller+1):
        if((num1 % i == 0) and (num2 % i == 0)):
            gcd = i

        return gcd
    
# driver code
num1 = int(input("Enter a first number"))
num2 = int(input("Enter a second number"))

print("the first gcd is :",compute_gcd(num1,num2))
print("the second gcd is : ",compute_gcd(num2,num1))