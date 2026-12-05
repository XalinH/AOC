import sys

sys.setrecursionlimit(5000)

part1 = []
part2 = []
inputFile = open("2026/day_4/input.txt", "r")
for line in inputFile:
    line = line.strip()
    part2 += line
    row = []
    for i in range(len(line)):
        row.append(line[i])
    part1.append(row)
    print(row)
inputFile.close()
print(part2)



sum = 0

letters = ["r", "o", "y", "g", "b", "v"]

# problemo 1

# seq = ["", ""]

# def adding(index, currentArray, checkingArray):
#     gotTrue = False
#     for i in range(len(letters)):
#         currentArray[index] = letters[i]
#         if(index == len(currentArray) - 1):
#             gotTrue = check(currentArray, checkingArray)
#         else:
#             gotTrue = adding(index + 1, currentArray, checkingArray)
#         if(gotTrue):
#             return True
#     return False




# def check(currentArray, checkingArray):
#     print(currentArray)
#     seqCount = 0
#     # print(currentArray)
#     for i in range(len(checkingArray)):
#         if(seqCount >= len(currentArray)):
#             seqCount = 0
#         if(checkingArray[i] != currentArray[seqCount] and checkingArray[i] != "?"):
#             return False
#         seqCount += 1
#     return True
    
    

# for i in range(len(part1)):    
#     allSame = True
#     firstLetter = "?"
#     for j in range(len(part1[i])):
#         if(part1[i][j] != "?"):
#             firstLetter = part1[i][j]
#     for j in range(len(part1[i])):
#         if(part1[i][j] != firstLetter and part1[i][j] != "?"):
#             allSame = False
#     if(allSame):
#         sum += 1
#         print(1)
#         continue


    # count = 2
    # seq = ["", ""]
    # for j in range(1, len(part1[i])):
    #     if(adding(0, seq, part1[i]) == True):
    #         break
    #     seq.append("")
    #     count += 1
    # sum += count
#     # for j in range(len(letters)):
#     #     seq[0] = letters[j]
#     #     for k in range(len(letters)):
#     #         seq[1] = letters[k]
#     #         solved = check(seq, part1[i])
#     #         if(solved):
#     #             break
#     #     if(solved):
#     #         break
#     print(count)







sol = "rrovbrgogryybvro"
solList = ["r"]
for i in range(1, len(sol)):
    solList.append("")
print(len(sol))



def adding(index, currentArray, checkingArray):
    global solList
    gotTrue = False
    # if(currentArray == solList):
    #     print("THIS IS IT")
    for i in range(len(letters)):
        currentArray[index] = letters[i]
        # print(currentArray)
        if(not checkIncrement(index, currentArray, checkingArray)):
            # print(currentArray)
            # print(solList)
            continue
        if(index == len(currentArray) - 1):
            gotTrue = check(currentArray, checkingArray)
        else:
            gotTrue = adding(index + 1, currentArray, checkingArray)
        if(gotTrue):
            return True
    return False




def check(currentArray, checkingArray):
    # print(currentArray)
    seqCount = 0
    # print(currentArray)
    for i in range(len(checkingArray)):
        if(seqCount >= len(currentArray)):
            seqCount = 0
        if(checkingArray[i] != currentArray[seqCount] and checkingArray[i] != "?"):
            return False
        seqCount += 1
    return True

def checkIncrement(index, currentArray, checkingArray):
    matches = True
    # print(currentArray)
    for i in range(index, len(checkingArray), len(currentArray)):
        # print(currentArray[index], checkingArray[i], index, i)
        if(checkingArray[i] != currentArray[index] and checkingArray[i] != "?"):
            matches = False
            break
    return matches





count = 2
seq = ["", ""]
for j in range(1, len(part2)):
    # print(seq)
    if(adding(0, seq, part2)):
        print("worked")
        break
    seq.append("")
    count += 1
sum += count



print(sum)