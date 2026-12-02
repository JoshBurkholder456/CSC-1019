#Joshua Burkholder
#When given a dollar value and the price of a candy bar, find the smallest ammount of chnage that needs to be returned
#While loop used to keep the script repeating
while True:
    amount = float(input("Input a dollar ammount: "))
    candyBar = float(input("Enter the cost of the candy bar: "))
    #The change that needs to be returned
    change = amount - candyBar
    print("Your total change is: ", change)

    #Calculations for finding out the required change in terms of Quarters, Dimes, Nickels, and Pennies
    numQuarters = change // 0.25
    numDimes = (change - (numQuarters * 0.25)) // 0.10
    numNickels = (change - (numQuarters * 0.25)-(numDimes * 0.10)) // 0.05
    numPennies = (change - (numQuarters * 0.25)-(numDimes * 0.10)-(numNickels * 0.05)) // 0.01
    #Statements that tell the user what their change is.
    print("You will get",numQuarters, "Quarters back.")
    print("You will get",numDimes, "Dimes back.")
    print("You will get",numNickels, "Nickels back.")
    print("You will get",numPennies, "Pennies back.")
    #Statement that asks if the user wants to terminate the program or not.
    restart = input("Do you wish to continue - Y to continue, Q to quit: ")
    if restart == "Q": 
        print("Ending Program")
        break
