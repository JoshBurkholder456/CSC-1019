#Joshua Burkholder
import random
maxNumber = int(input("Enter an integer between 1 and 1000: "))

with open("randomfile.txt", "w") as myFile:
    for num in range(maxNumber):
        ranNum = random.randint(1, 1000)
        myFile.write(f"{ranNum}\n")

with open("randomfile.txt", "r") as myFile:
    numbers = [float(line.strip()) for line in myFile if line.strip()]

sum = sum(numbers)
average = sum / len(numbers)

with open("results.txt", "w") as myFile:
    myFile.write(f"Sum: {sum} \n")
    myFile.write(f"Average: {average:.2f} \n")
