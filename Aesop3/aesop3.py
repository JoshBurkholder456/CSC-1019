#Joshua Burkholder
inFile = "aesop.txt"
outFile = "aesop.out"

def WordCount():
    word_counts = {}
    try:
        with open(inFile, 'r') as file:
            text = file.read()
            word = text.split()
            for word in word:
                word = word.strip(".,!?:;\"'()[]{}-").lower()
                word_counts[word] = word_counts.get(word, 0) + 1
            return word_counts
    except Exception as e:
        print(f"There was an error reading the file: {e}")
        exit()

def SortWords(item):
    return item[1]

word_counts = WordCount()

sorted_words = sorted(word_counts.items(), key=SortWords, reverse=True)

try:
    with open(outFile, "w") as file:
        for word, count in sorted_words:
            file.write(f"{word}: {count}\n")
except Exception as e:
    print(f"There was an error writing to file: {e}")
    exit()