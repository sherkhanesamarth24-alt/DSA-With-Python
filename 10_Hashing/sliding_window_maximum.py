# DSA - Queue Program 10: Sliding Window Maximum

from collections import deque

arr = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3

dq = deque()
result = []

for i in range(len(arr)):

    # Remove indices outside the current window
    while dq and dq[0] <= i - k:
        dq.popleft()

    # Remove smaller elements from the rear
    while dq and arr[dq[-1]] <= arr[i]:
        dq.pop()

    # Add current index
    dq.append(i)

    # Store maximum once the window is complete
    if i >= k - 1:
        result.append(arr[dq[0]])

print("Array:", arr)
print("Window Size:", k)
print("Maximums:", result)