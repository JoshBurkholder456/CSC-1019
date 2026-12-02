#Joshua Burkholder
while True:
    try:
        amount = float(input("Input a dollar amount: "))
        candyBar = float(input("Enter the cost of the candy bar: "))
        if amount < 0 or candyBar < 0:
            print("Amounts cannot be negative. Please try again.")
            continue
    except ValueError as e:
        print("You did not input a dollar amount, please try again")
        continue

    if amount < candyBar:
        print(f"You cannot buy a ${candyBar:.2f} dollar candy bar with ${amount:.2f} dollars")
        break

    change = amount - candyBar
    print(f"Your total change is: {change:.2f}")

    cents = round(change * 100)
    numQuarters = cents // 25
    numDimes = (cents - (numQuarters * 25)) // 10
    numNickels = (cents - (numQuarters * 25)-(numDimes * 10)) // 5
    numPennies = (cents - (numQuarters * 25)-(numDimes * 10)-(numNickels * 5)) // 1

    print(f"You will get {numQuarters:.0f} Quarters back.")
    print(f"You will get {numDimes:.0f} Dimes back.")
    print(f"You will get {numNickels:.0f} Nickels back.")
    print(f"You will get {numPennies:.0f} Pennies back.")

    restart = input("Do you wish to continue - Y to continue, Q to quit: ")
    if restart == "Q": 
        print("Ending Program")
        break
