#Joshua Burkholder
#Given 3 integer values, sort them, then find the sum, average and the product of those values
a = int(input("Input a value for a: "))
b = int(input("Input a value for b: "))
c = int(input("Input a value for c: "))
#State the three values
print("You have inputed the following values:" " " "a =", a, ",b =", b,",c =", c)
#Sort the three numbers from smallest to largest
if (a > b):
    d = a 
    a = b 
    b = d
if (a > c):
    d = a
    a = c
    c = d
if (b > c):
    d = b 
    b = c 
    c = d
    
print("The order from smallest to largest is:", a,",", b,",", c)

#The sum of the three inputs
sum = a + b + c
#The average of the three values
average = sum / 3
#The product of the three values
product = a * b * c

#Output of the 3 results
print("The sum is:", sum)
print("The average is:", average)
print("The product is:", product)
