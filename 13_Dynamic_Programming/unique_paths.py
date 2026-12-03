# Unique Paths using Dynamic Programming

def unique_paths(m, n):

    dp = [[1] * n for _ in range(m)]

    for i in range(1, m):
        for j in range(1, n):

            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

    return dp[m - 1][n - 1]


rows = 3
columns = 3

result = unique_paths(rows, columns)

print("Total Unique Paths:", result)