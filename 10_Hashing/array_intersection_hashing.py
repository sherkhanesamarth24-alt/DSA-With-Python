# DSA - Hashing Program 06: Array Intersection

arr1 = [10, 20, 30, 40, 50]
arr2 = [30, 40, 50, 60, 70]

# Convert first array into set
set1 = set(arr1)

intersection = []

# Find common elements
for num in arr2:
    if num in set1 and num not in intersection:
        intersection.append(num)

print("Array 1:", arr1)
print("Array 2:", arr2)
print("Common Elements:", intersection)