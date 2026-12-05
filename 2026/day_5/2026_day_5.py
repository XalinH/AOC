import math
import time
import sys

sys.setrecursionlimit(5000)

part1 = []
part2 = []
inputFile = open("2026/day_5/input.txt", "r")
for line in inputFile:
    line = line.strip()
    part1 = line.split(" ")
inputFile.close()


for i in range(len(part1)):
    part1[i] = part1[i].strip("[").strip("]")

for i in range(len(part1)):
    if(len(str(part1[i])) == 1):
        part2.append(part1[i])
    elif(str(part1[i])[0] == "0"):
        part2.append(part1[i])

print(part1)
print("s")
print(part2)
totals = []

def regPress(currentValue, addAmount):
    return int(str(currentValue) + str(addAmount))

def multiPress(currentValue, multAmount):
    return currentValue * int(multAmount)

def divPress(currentValue, divAmount):
    return math.floor(currentValue / int(divAmount))

def setPress(currentValue, changeVals):
    result = ""
    for i in range(len(str(currentValue))):
        if(str(currentValue)[i] == str(changeVals)[0]):
            result += str(changeVals)[3]
            continue
        result += str(currentValue)[i]
    return int(result)

def toOct(currentValue):
    result = 0

    i = len(str(currentValue)) - 1
    while(i >= 0):
        # print(i)
        multiplicity = 1
        while(True):
            # print(8**i * multiplicity)
            if(currentValue - 8**(i + 1) * multiplicity >= 0):
                result += (multiplicity) * (10**(i + 1))
                currentValue -= (8**(i + 1) * multiplicity)
            if(currentValue - (8**i * multiplicity) < 0):
                result += (multiplicity - 1) * (10**i)
                currentValue -= (8**i * (multiplicity - 1))
                # print(multiplicity - 1)
                # time.sleep(1)
                break
            multiplicity += 1
        if(len(str(currentValue)) - 1 != i):
            i -= 1
        if(currentValue < 8):
            result += currentValue
            break
        # print(currentValue)
    return result

def backspace(currentValue):
    if(len(str(currentValue)) == 1):
        return 0
    return int(str(currentValue)[0:-1])

def checkAll(givenVal):
    global totals
    global part1

    for i in range(len(part1)):
        currentValue = givenVal
        if(len(part1[i]) == 1):
            currentValue = regPress(currentValue, part1[i])
        elif(part1[i][0] == "*"):
            currentValue = multiPress(currentValue, part1[i][1:])
        elif(part1[i][0] == "/"):
            currentValue = divPress(currentValue, part1[i][1:])
        elif(part1[i][0] == "o"):
            currentValue = toOct(currentValue)
        elif(part1[i][0] == "b"):
            currentValue = backspace(currentValue)
        else:
            currentValue = setPress(currentValue, part1[i])
        if(currentValue == 4):
            print("hiy")
        if(currentValue not in totals and len(str(currentValue)) <= 4):
            totals.append(currentValue)
            checkAll(currentValue)


for i in range(len(part2)):
    thisVal = 0
    if(len(str(part2[i])) == 1):
        thisVal = regPress(thisVal, part2[i])
    else:
        thisVal = setPress(thisVal, part2[i])
    print(thisVal)
    checkAll(thisVal)

totals = list(dict.fromkeys(totals))
sum = 0
totals.sort()
print(totals)
print()
for i in range(len(totals)):
    sum += totals[i]
print(sum)