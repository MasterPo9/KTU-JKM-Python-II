import string


lines = 0
linesNotEmpty = 0
currentLine = 0
aliceCount = 0
aliceCountIndex = 0
aliceBiggestCount = 0
biggestLetter = ""
biggestLetterCount = 0
bigLettrAliceLine = ""
bigLettrCntAliceLine = 0

alphabet = {letter: 0 for letter in string.ascii_lowercase}
alphabetAliceLine = alphabet.copy()

with open("harrypotter.txt" , "r") as f:
    for l in f:
        for letter in l.lower(): # only lower
            if letter in alphabet:
                alphabet[letter] += 1
                if alphabet[letter] > biggestLetterCount:
                    biggestLetter = letter
                    biggestLetterCount = alphabet[letter]
            elif letter != " ": #add symbol to alphabet if not already in dict
                alphabet[letter] = 1

        currentLine += 1 #used for finding the line of things later
        lines += 1
        if l.strip() != "":
            linesNotEmpty += 1
        aliceCount = l.count("Alice")

        if aliceCount > aliceBiggestCount: #check the largest amount of "Alice" repetitions in one line
            aliceBiggestCount = aliceCount
            aliceCountIndex = currentLine
            aliceBiggestCountLine = l

    for letter in aliceBiggestCountLine.lower():  # only in the alice line
        if letter in alphabetAliceLine:
            alphabetAliceLine[letter] += 1
            if alphabetAliceLine[letter] > bigLettrCntAliceLine:
                bigLettrAliceLine = letter
                bigLettrCntAliceLine = alphabetAliceLine[letter]
        elif letter != " ":  # add symbol to alphabet if not already in dict
            alphabetAliceLine[letter] = 1


    print(f"line amount: {lines}")
    print(f"not empty line amount: {linesNotEmpty}")
    print(f"max alice amounts in one line, where the amount is {aliceBiggestCount} in line {aliceCountIndex}.\nThe line is:\n{aliceBiggestCountLine}")
    print(f"\nThe most repeating letter is {biggestLetter} which has {biggestLetterCount} repetitions.")
    print(f"However, in the Alice line we found above, the most repeating letter is {bigLettrAliceLine} with {bigLettrCntAliceLine} repetitions.")