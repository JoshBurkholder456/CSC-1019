#Joshua Burkholder
inFile = "aesop.txt"
outFile = "results.txt"

countA = 0
countE = 0
countI = 0
countO = 0
countU = 0
totalVowels = 0

with open(inFile, "r") as myFile:
    text = myFile.read().lower()    
    for char in text:
        if char == 'a':
            countA += 1
            totalVowels += 1
        elif char == 'e':
            countE += 1
            totalVowels += 1
        elif char == 'i':
            countI += 1
            totalVowels += 1
        elif char == 'o':
            countO += 1
            totalVowels += 1
        elif char == 'u':
            countU += 1
            totalVowels += 1

with open(outFile, "w", encoding="utf-8") as outfile:
    outfile.write(f"The vowel A shows up {countA} times \n")
    outfile.write(f"The vowel E shows up {countE} times \n")
    outfile.write(f"The vowel I shows up {countI} times \n")
    outfile.write(f"The vowel O shows up {countO} times \n")
    outfile.write(f"The vowel U shows up {countU} times \n")
    outfile.write("\n")
    outfile.write(f"Total Vowels: {totalVowels}\n")
