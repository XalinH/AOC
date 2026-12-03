part1 = []
part2 = []
inputFile = open("2026/day_3/input.txt", "r")
for line in inputFile:
    line = line.strip()
    row = []
    for i in range(len(line)):
        row.append(line[i])
    part1.append(row)

    print(line)
inputFile.close()



# problemo 1
total = 0

for i in range(len(part1)):
    for j in range(len(part1[i])):
        if(part1[i][j] == "#"):
            for k in range(i + 1, len(part1)):
                if(part1[k][j] == "#"):
                    if(j + (k - i) < len(part1[i]) and part1[i][j + (k - i)] == "#" and part1[k][j + (k - i)] == "#"):
                        total += 1

print(total)



# problemo 2
for i in range(len(part1)):
    for j in range(len(part1[i])):
        if(part1[i][j] == "#"):
            for k in range(i + 1, len(part1)):
                for l in range(len(part1[k])):
                    if(part1[k][l] == "#" and j != l):
                        horizDist = abs(l - j)
                        vertDist = abs(k - i)
                        # print(horizDist, vertDist)
                        guess1 = [0, 0]
                        guess2 = [0, 0]
                        if(l > j):
                            guess1[0] = i + horizDist
                            guess1[1] = j - vertDist
                            guess2[0] = k + horizDist
                            guess2[1] = l - vertDist
                        else:
                            continue
                        if(guess1[0] < len(part1) and guess1[1] >= 0 and guess1[1] < len(part1[i]) and guess2[0] < len(part1) and guess2[1] >= 0 and guess2[1] < len(part1[i])):
                            if(part1[guess1[0]][guess1[1]] == "#" and part1[guess2[0]][guess2[1]] == "#"):
                                i
                                total += 1

                        
print(total)