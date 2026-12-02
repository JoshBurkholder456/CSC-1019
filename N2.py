# Joshua Burkholder
# When given a name and 3 values, state the name and the values they inputted, then find the sum, average, and product of those values
name = input("What is your name? ")
a = int(input("Enter the first number "))
b = int(input("Enter the second number "))
c = int(input("Enter the third number "))
#Printing the name and the 3 inputted values
print(name, "Entered 3 numbers,", a, b, c)
#Calculating for the sum average and product
sm = a + b + c
avg = sm / 3
pr = a * b * c
#Printing the 3 calculated values based of the input values
print("The sum of the 3 numbers is", sm)
print("The average of the 3 numbers is", avg)
print("The product of the 3 numbers is", pr)
