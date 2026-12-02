#Josh, Hayden, Ronan
#When a random number is generated and the user guesses, the program will tell them if they are within 7 units and if they need to go higher or lower
import random
#Loop that will allow the program to repeat itself
while True:
#Random number is generated and the user is asked to guess
    ranNum = random.randint(1,100)
    guess = int(input("Guess a number between 1 - 100: "))
#Code used to determine if the guess is is correct or not
    while guess != ranNum:
            if guess > ranNum:
                print("Lower")
            if guess < ranNum:
                print("Higher")
            if abs(guess - ranNum) <= 7:
                print("Within 7 integers")
            guess = int(input("Try Again: "))
            if guess == ranNum:
                print("Guess is Correct")
#Ask the user if they want to play again
    restart = input("Would you like to continue the game - Press any button to continue, press q to stop. ")
    if restart == "q":
        print("Stopping Game")
        break
