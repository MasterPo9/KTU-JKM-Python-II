lines = 0
linesNotEmpty = 0
harryBigLineCnt = 0
harryBigLineNum = 0
harryBiggestLineReadout = ""
harryBiggestCount = 0
biggestLetter = ""
biggestLetterCount = 0
biggestLetterBL = ""
biggestLetterCountBL = 0
letters = {}
lettersBL = {}


with open("harrypotter.txt", "r") as f:
    for l in f:
        for letter in l:
            if letter in letters:
                letters[letter] += 1

                if letters[letter] > biggestLetterCount:
                    biggestLetter = letter
                    biggestLetterCount = letters[letter]

            elif letter not in [" ", "e"]:
                letters[letter] = 1


        lines += 1
        if l.strip() != "":
            linesNotEmpty += 1

        harryBigLineCnt = l.count("Harry")
        if harryBigLineCnt > harryBiggestCount:
            harryBiggestCount = harryBigLineCnt
            harryBigLineNum = lines
            harryBiggestLineReadout = l

for letter in harryBiggestLineReadout:
    if letter in lettersBL:
        lettersBL[letter] += 1
        if lettersBL[letter] > biggestLetterCountBL:
            biggestLetterBL = letter
            biggestLetterCountBL = lettersBL[letter]

    elif letter not in ["e", " "]:
        lettersBL[letter] = 1


print(f"number of lines: {lines}")
print(f"number of lines not empty: {linesNotEmpty}")
print(f"line where harry repeats the most: {harryBigLineNum}\nit is:\n{harryBiggestLineReadout}\nCount of harry in the line: {harryBiggestCount}")
print(f"most repeated letter is {biggestLetter} with {biggestLetterCount} repetitions")
print(f"most repeated letter in the most harry line is {biggestLetterBL} with {biggestLetterCountBL} repetitions\n(for {biggestLetter}, {lettersBL[biggestLetter]})")