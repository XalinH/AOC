nums = []
numCounts = []
inputFile = open("2026/day_1/input.txt", "r")
for line in inputFile:
    line = line.strip()
    nums.append(int(line))
inputFile.close()
for i in range(1000) :
    numCounts.append(0)

for i in range(len(nums)):
    print(nums[i])
    numCounts[nums[i]] += 1

# solution 1
max1 = 0
max2 = 0
max3 = 0

for i in range(len(numCounts)) :
    if(numCounts[i] > numCounts[max1]):
        max3 = max2
        max2 = max1
        max1 = i
    elif(numCounts[i] > numCounts[max2]):
        max3 = max2
        max2 = i
    elif(numCounts[i] > numCounts[max3]):
        max3 = i
print(max1 * max2 * max3)




# solution 2
max1 = 140
max2 = 140
max3 = 140

for i in range(len(numCounts)) :
    if(numCounts[i] != 0):
        if(numCounts[i] < numCounts[max1]):
            max3 = max2
            max2 = max1
            max1 = i
        elif(numCounts[i] < numCounts[max2]):
            max3 = max2
            max2 = i
        elif(numCounts[i] < numCounts[max3]):
            max3 = i
print(max1 * max2 * max3)