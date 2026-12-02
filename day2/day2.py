with open("input.txt", encoding="utf-8") as chars:
    #list of instructions
    instructionsList = list(chars.read().strip())

print(instructionsList)

# execute instructions
def executeInstructions(instructions):
    # repeating pattern
    pattern=["r","o","y","g","b","v"]

    previousPosition=0
    totalDistance=0
    for i in instructions:
        for p in pattern:
            if  i == p:
                nextPosition = pattern.index(p)
                if nextPosition > previousPosition:
                    move = nextPosition - previousPosition
                else:
                    # loop around for equal positions (6-0 aka 6) or prevPosition bigger than nextPosition
                    move = 6 - (previousPosition - nextPosition)

                previousPosition = nextPosition
                totalDistance += move
    print("totalDistance:", totalDistance)


executeInstructions(instructionsList)

# PART 2
# edit instructions to maximize bot movements
# best pattern: r(n), v(n), b(n), g(n), y(n), o(n) => each time letter changes, it need to make the max movement, 5 steps
# create new inputs to reflect that

longestInputPattern = ["r","v","b","g","y","o"]
longestInputMap: dict[str, int] = {}
longestInputText = ""

# count how many times each letter is repeated and map it with longest sequence
for p in longestInputPattern:
    longestInputMap[p] = instructionsList.count(p)

for p, count in longestInputMap.items():
    for _ in range(count):
        longestInputText +=p

# write new instructions
with open("longest-instructions.txt", "w") as l:
    l.write(longestInputText)

# read new instructions and execute
with open("longest-instructions.txt", encoding="utf-8") as chars:
    longestInstructionsList = list(chars.read().strip())

executeInstructions(longestInstructionsList)