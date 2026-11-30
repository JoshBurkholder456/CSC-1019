#Joshua Burkholder
myFile = "random_numbers.txt"
with open(myFile, "r") as File:
    numbers = [float(line.strip()) for line in File if line.strip()]

smallest = min(numbers)
largest = max(numbers)
amount = len(numbers)

print(f"Smallest number: {smallest}")
print(f"Biggest number: {largest}")
print(f"Total amount of numbers: {amount}")
