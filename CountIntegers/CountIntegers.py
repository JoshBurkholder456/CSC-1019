#Joshua Burkholder
smallFile = "random_numbers.txt"
bigFile = "random_numbers_big.txt"
with open(smallFile, "r") as File:
    numbers = [float(line.strip()) for line in File if line.strip()]

smallest = min(numbers)
largest = max(numbers)
amount = len(numbers)

print("Small File")
print("")
print(f"Smallest number: {smallest}")
print(f"Biggest number: {largest}")
print(f"Total amount of numbers: {amount}")

with open(bigFile, "r") as File:
    numbers = [float(line.strip()) for line in File if line.strip()]

smallest = min(numbers)
largest = max(numbers)
amount = len(numbers)

print("")
print("Big File")
print("")
print(f"Smallest number: {smallest}")
print(f"Biggest number: {largest}")
print(f"Total amount of numbers: {amount}")
