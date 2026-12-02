#Joshua Burkholder
inFile = "aesop.txt"
outFile = "theresults.txt"

def CountThe(inFile):
    with open(inFile, 'r') as file:
        text = file.read()
        word = text.split()
        countThe = 0
        for word in word:
            word = word.strip(".,!?:;")
            if word.lower() == "the":
                countThe += 1
        return countThe

countThe = CountThe(inFile)

with open(outFile, "w") as outfile:
    outfile.write(f"The word 'the' shows up {countThe} times.")
