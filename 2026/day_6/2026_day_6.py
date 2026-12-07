import math

part1 = []
part2 = []
part3 = []
part4 = []
part5 = []
inputFile = open("2026/day_6/input.txt", "r")
for line in inputFile:
    line = line.strip()
    part1.append(line.split("-")[0])
    part3.append(line.split("-")[0])
    part2.append(line.split("-")[1].split(","))
    for i in range(len(line.split("-")[1].split(","))):
        part3.append(line.split("-")[1].split(",")[i])
inputFile.close()
# print(part1)
# print(part2)
part3 = list(dict.fromkeys(part3))
part3.sort()
# print(part3)
# print(len(part3))

for i in range(len(part3)):
    part4.append(0)
    part5.append([])
    if(part3[i] in part1):
        for j in range(len(part2[part1.index(part3[i])])):
            part4[i] += 1
            part5[i].append(part2[part1.index(part3[i])][j])

for i in range(len(part2)):
    for j in range(len(part2[i])):
        part4[part3.index(part2[i][j])] += 1
        part5[part3.index(part2[i][j])].append(part1[i])

# print(part4)

fails1 = []
fails2 = []
sol = []
tempSol = []
killAttempt = False

for i in range(len(part4)):
    if(part4[i] < 4):
        fails1.append(part3[i])
        fails2.append(0)

# print(fails1)

def resetSol():
    global sol
    global tempSol
    sol = []
    tempSol = []
    for _ in range(int(len(part3)**0.5)):
        row = []
        for _ in range(int(len(part3)**0.5)):
            row.append(0)
        sol.append(row)
        tempSol.append(row)

# print(len(part3))
# print(len(part5[0]))
# print(len(fails1))

# for i in range(int(math.floor((1681**0.5) / 2))):
#     needToAdd = []
#     for j in range(len(part3)):
#         for k in range(len(part5[j])):
#             if(part5[j][k] in fails):
#                 needToAdd.append(part3[j])
#                 break

#     for j in range(len(needToAdd)):
#         fails.append(needToAdd[j])
#         part4.pop(part3.index(needToAdd[j]))
#         part5.pop(part3.index(needToAdd[j]))
#         part3.remove(needToAdd[j])

# print(len(part3))

for i in range(math.floor(int(len(part3)**0.5) / 2) - 1):
    numsToAdd = []
    for j in range(len(part3)):
        for k in range(len(part5[j])):
            if(part5[j][k] in fails1):
                numsToAdd.append(part3[j])
                break

    # print(numsToAdd)
    counting = 0
    for j in range(len(numsToAdd)):
        if(numsToAdd[j] not in fails1):
            fails1.append(numsToAdd[j])
            fails2.append(i + 1)
            # print(numsToAdd[j])
            counting += 1
    # print(counting)

# print("hit")
# print(part3)
# print(fails2)
# print(part4.count(3))

for i in range(len(part3)):
    if(part3[i] not in fails1):
        print(part3[i])

# print(part5[part3.index('1246')])




# problemo 2

for i in range(len(part4)):
    if(part4[i] == 2):
        print(part3[i], i)

resetSol()

# stuff you can edit
sol[0][0] = part3[639]
part5.pop(639)
part4.pop(639)
part3.pop(639)
for i in range(1, len(sol[0])):
    for j in range(len(part3)):
        if(sol[0][i - 1] in part5[j] and part4[j] < 4):
            sol[0][i] = part3[j]
            part5.pop(j)
            part4.pop(j)
            part3.pop(j)
            break
for i in range(1, len(sol)):
    for j in range(len(part3)):
        if(sol[i - 1][0] in part5[j] and part4[j] < 4):
            sol[i][0] = part3[j]
            part5.pop(j)
            part4.pop(j)
            part3.pop(j)
            break

for i in range(1, len(sol)):
    for j in range(1, len(sol[i])):
        for k in range(len(part3)):
            if(sol[i][j - 1] in part5[k] and sol[i - 1][j] in part5[k]):
                sol[i][j] = part3[k]
                part5.pop(k)
                part4.pop(k)
                part3.pop(k)
                break

indexes = []
for i in range(len(sol)):
    for j in range(len(sol[i])):
        if(sol[i][j] == '1'):
            indexes.append(['1', i, j])
        elif(sol[i][j] == '2'):
            indexes.append(['2', i, j])
        elif(sol[i][j] == '3'):
            indexes.append(['3', i, j])
        elif(sol[i][j] == '2026'):
            indexes.append(['2026', i, j])

for i in indexes:
    if(i[0] == '1'):
        index1Add = 47 - i[1]
        index2Add = 30 - i[2]
for i in indexes:
    print(i[0], i[1] + index1Add, i[2] + index2Add)