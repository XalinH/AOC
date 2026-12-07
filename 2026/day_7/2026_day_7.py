part1 = []
part2 = []
part3 = []

inputFile = open("2026/day_7/input.txt", "r")
for line in inputFile:
    line = line.strip()
    if(line.find("is at") != -1):
        print(line)
        part1.append([line.split()[0], int(line.split()[3].split(",")[0]), int(line.split()[3].split(",")[1])])
    elif(line.find("from") != -1):
        part2.append([line.split()[0], int(line.split()[2].split(",")[0]), int(line.split()[2].split(",")[1]), line.split()[4]])
    else:
        part3.append([line.split()[0], line.split()[3], line.split()[5]])
inputFile.close()



print(len(part1))
print()
addCount = 0
find = 'X'

# while(True):
for i in range(25):
    forRemoval = []
    # print(part2)
    # print(part3)
    for i in range(len(part2)):
        # print(part2[i])
        for j in range(len(part1)):
            if(part1[j][0] == part2[i][3] and [part2[i][0], part2[i][1] + part1[j][1], part2[i][2] + part1[j][2]] not in part1):
                part1.append([part2[i][0], part2[i][1] + part1[j][1], part2[i][2] + part1[j][2]])
                addCount += 1

    # forRemoval.sort()
    
    for i in range(len(part2)):
        for j in range(len(part1)):
            if(part1[j][0] == part2[i][0] and [part2[i][3], part1[j][1] - part2[i][1], part1[j][2] - part2[i][2]] not in part1):
                part1.append([part2[i][3], part1[j][1] - part2[i][1], part1[j][2] - part2[i][2]])
                addCount += 1


    forRemoval = []
    for i in range(len(part3)):
        coord1 = -1
        coord2 = -1
        coord3 = -1
        for j in range(len(part1)):
            if(part1[j][0] == part3[i][1]):
                coord1 = j
            elif(part1[j][0] == part3[i][2]):
                coord2 = j
            elif(part1[j][0] == part3[i][0]):
                coord3 = j

        if(coord1 != -1 and coord2 != -1 and coord3 == -1):
            part1.append([part3[i][0], int((part1[coord1][1] + part1[coord2][1]) / 2), int((part1[coord1][2] + part1[coord2][2]) / 2)])
            addCount += 1

    # forRemoval.sort()
    

    for i in range(len(part3)):
        coord1 = -1
        coord2 = -1
        coord3 = -1
        for j in range(len(part1)):
            if(part1[j][0] == part3[i][0]):
                coord1 = j
            if(part1[j][0] == part3[i][1]):
                coord2 = j
            if(part1[j][0] == part3[i][2]):
                coord3 = j
        if(coord1 != -1 and coord2 != -1 and coord3 == -1):
            part1.append([part3[i][2], part1[coord1][1] + (part1[coord1][1] - part1[coord2][1]), part1[coord1][2] + (part1[coord1][2] - part1[coord2][2])])
            addCount += 1

    for i in range(len(part3)):
        coord1 = -1
        coord2 = -1
        coord3 = -1
        for j in range(len(part1)):
            if(part1[j][0] == part3[i][0]):
                coord1 = j
            if(part1[j][0] == part3[i][2]):
                coord2 = j
            if(part1[j][0] == part3[i][1]):
                coord3 = j
        if(coord1 != -1 and coord2 != -1 and coord3 == -1):
            part1.append([part3[i][1], part1[coord1][1] + (part1[coord1][1] - part1[coord2][1]), part1[coord1][2] + (part1[coord1][2] - part1[coord2][2])])
            addCount += 1

    killSwitch = False
    for i in part1:
        if(i[0] == find):
            # print(i)
            killSwitch = True

    if(killSwitch):
        break

    print(addCount)

print(len(part1))

for i in part1:
    if(i[0] == find):
        print(i)
for i in part2:
    if(i[0] == find):
        print(i)
for i in part3:
    if(i[0] == find):
        print(i)


# print(part1)
# print()
# print(part2)
# print()
# print(part3)