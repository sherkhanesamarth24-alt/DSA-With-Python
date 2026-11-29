# DSA - Hashing Program 05: First Non-Repeating Element

arr = [4, 5, 1, 2, 1, 4, 5]

frequency = {}

# Step 1: Count frequency
for num in arr:
    frequency[num] = frequency.get(num, 0) + 1

# Step 2: Find first non-repeating element
for num in arr:
    if frequency[num] == 1:
        print("First Non-Repeating Element:", num)
        break
else:
    print("No Non-Repeating Element Found")