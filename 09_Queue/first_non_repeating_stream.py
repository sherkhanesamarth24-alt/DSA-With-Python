# DSA - Queue Program 09: First Non-Repeating Character in a Stream

from collections import deque

stream = "aabc"

queue = deque()
frequency = {}

for ch in stream:

    # Update frequency
    frequency[ch] = frequency.get(ch, 0) + 1

    # Add character to queue
    queue.append(ch)

    # Remove repeating characters from front
    while queue and frequency[queue[0]] > 1:
        queue.popleft()

    # Print first non-repeating character
    if queue:
        print("First Non-Repeating:", queue[0])
    else:
        print("First Non-Repeating: -1")