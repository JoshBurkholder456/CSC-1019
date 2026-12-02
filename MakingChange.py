#Joshua Burkholder
#When given a dollar value and the price of a candy bar, find the smallest ammount of chnage that needs to be returned
amount = float(input("Input a dollar ammount: "))
candyBar = float(input("Enter the cost of the candy bar: "))
#The change that needs to be returned
change = amount - candyBar
print("Your total change is: ", change)

#Calculations for finding out the required change in terms of Quarters, Dimes, Nickels, and pennies
numQuarters = change // 0.25
numDimes = (change - (numQuarters * 0.25)) // 0.10
numNickels = (change - (numQuarters * 0.25)-(numDimes * 0.10)) // 0.05
numPennies = (change - (numQuarters * 0.25)-(numDimes * 0.10)-(numNickels * 0.05)) // 0.01
print("You will get",numQuarters, "Quarters back.")
print("You will get",numDimes, "Dimes back.")
print("You will get",numNickels, "Nickels back.")
print("You will get",numPennies, "Pennies back.")
