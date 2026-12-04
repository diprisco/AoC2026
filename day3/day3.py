with open("test-input.txt", encoding="utf-8") as lines:
    #get map
    lines = lines.read().splitlines()
    list_map: dict[int, list[int]] = {}

    for n in range(len(lines)):
        if len(lines[n].strip()):
            char_list = {char_index for char_index, char in enumerate(lines[n]) if char == "#"}
            list_map[n] = list(sorted(char_list))
            print(list_map)

    #list_map done, keep only position of trees per line

    #if a line doesn't exist do not check further

    comparisons = 0
    squares_found = 0

    for index, sublist in list_map.items():
        # check squares only if there's 2 or more trees in a line
        # check line equal to diff between 2 trees position and check for the same pattern
        for n in range(len(sublist)-1):
            current_tree = sublist[n]
            for r in range(n+1, len(sublist)):
                next_tree = sublist[r]
                diff = abs(current_tree - next_tree)
                print(current_tree)
                print(next_tree)
                print (diff)
                if index+diff in list_map:
                    print("line", diff, ": ", list_map[index+diff])
                else:
                    print("OUT OF RANGE")
                if index+diff in list_map and  list_map[index+diff].count(current_tree) and list_map[index+diff].count(next_tree):
                    print("square found")
                    squares_found += 1
                else:
                    print("nope")
                comparisons += 1


    print("TOTAL COMPARISONS:", comparisons)
    print("TOTAL SQUARES:", squares_found)


# PART 2
# WHY

