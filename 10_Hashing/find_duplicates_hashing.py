# DSA - Hashing Program 04: Find Duplicates

arr = [10, 20, 30, 20, 40, 10, 50, 30]

seen = set()
duplicates = set()

for num in arr:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)

print("Array:", arr)
print("Duplicates:", sorted(duplicates))