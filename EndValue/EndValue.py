#Joshua Burkholder
def EndValue():
    endValue = int(input("Input an integer: "))
    return endValue

def AddItUp(endValue):
    result = sum(range(endValue+1))
    return result

def WriteToFile(result, endValue):
    outFile = "Results.txt"
    with open(outFile, "w") as myFile:
        myFile.write(f"The sum of all integers from 1 to {endValue} ")
        myFile.write(f"is {result}")

endValue = EndValue()
result = AddItUp(endValue)
WriteToFile(result, endValue)
print(f"The sum of all integers from 1 to {endValue} is {result}")