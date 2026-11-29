# DSA - Hashing Program 02: Character Frequency

string = "programming"

frequency = {}

# Count each character
for char in string:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

# Display frequency
print("String:", string)
print("Character Frequency:")

for char, count in frequency.items():
    print(char, ":", count)