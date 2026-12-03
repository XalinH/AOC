part1 = []
part2 = [0, 0, 0, 0, 0, 0]
inputFile = open("2026/day_2/input.txt", "r")
for line in inputFile:
    line = line.strip()
    for i in range(len(line)):
        part1.append(line[i])
inputFile.close()


# problemo 1
print(part1)
distance = 0
colors = "roygbv"
current = "r"
for i in range(len(part1)):
    if(colors.find(part1[i]) > colors.find(current)):
        distance += colors.find(part1[i]) - colors.find(current)
        colors = colors[colors.find(part1[i]):6] + colors[0:colors.find(part1[i])]
        current = part1[i]
        # print(i)
    else:
        distance += 6
        # print("hit")
        
print(distance)


# problemo 2
for i in range(len(part1)):
    if(part1[i] == "r"):
        part2[0] += 1
    if(part1[i] == "o"):
        part2[1] += 1
    if(part1[i] == "y"):
        part2[2] += 1
    if(part1[i] == "g"):
        part2[3] += 1
    if(part1[i] == "b"):
        part2[4] += 1
    if(part1[i] == "v"):
        part2[5] += 1

distance = part2[0] * 6
additional = 5
for i in range(len(part2) - 1, 0, -1):
    if(part2[i] != 0):
        distance += additional
        distance += (part2[i] - 1) * 6
        additional = 5
    else:
        additional -= 1
print(distance)