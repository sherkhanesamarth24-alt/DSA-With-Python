# DSA - Hashing Program 01: Hashing Basics & Frequency Counter

arr = [10, 20, 10, 30, 20, 10, 40, 30]

frequency = {}

# Count frequency using hashing
for num in arr:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print("Array:", arr)
print("Frequency:", frequency)

# Search using Hashing
target = 30

if target in frequency:
    print(target, "is present")
    print("Frequency:", frequency[target])
else:
    print(target, "is not present")