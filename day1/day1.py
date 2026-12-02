#PART 1
with open("input.txt", encoding="utf-8") as l:
    #list of numbers to compare
    lines = l.read().splitlines()

#init final map to check how many times a number appears
linesWRep: dict[str, int] = {}

#cycle each value, count each value in the list and assign to new map
for line in lines:
    linesWRep[line] = lines.count(line)

# order by most repeated numbers
linesWRepSorted = dict(sorted(linesWRep.items(), key=lambda kv: kv[1]))

#externalized fn to multiply most and less repeated numbers
def multiplyNumbersList(numberList):
    total=1
    for n in numberList:
        print(n)
        total = n*total

    print(total)

#get 3 most repeated numbers
numberListMost = [int(item[0]) for item in list(linesWRepSorted.items())[-3:]]
print(numberListMost)

# get multiplication between 3 most repeated numbers
multiplyNumbersList(numberListMost)

#PART 2
#get 3 less repeated numbers
numberListLess = [int(item[0]) for item in list(linesWRepSorted.items())[:3]]
print(numberListLess)

# get multiplication between 3 less repeated numbers
multiplyNumbersList(numberListLess)