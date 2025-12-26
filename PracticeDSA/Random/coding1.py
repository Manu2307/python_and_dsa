# Problem 1: Minimum Path Sum
#
# Description:
# Given a m x n grid filled with non-negative numbers, find a path from top-left to bottom-right which minimizes the sum of numbers along the path. You can only move right or down.
#
# Sample Input 1:
#  [[1,3,1],[1,5,1],[4,2,1]]
#  Sample Output 1:
#  7 (path = 1→3→1→1→1)
#
# Sample Input 2:
#  [[1,2,3],[4,5,6]]
#  Sample Output 2:
#  12 (path = 1→2→3→6)


def min_path_sum(sample_input):
    m, n = len(sample_input), len(sample_input[0])

    dp = [[0] * n for _ in range(m)]
    dp[0][0] = sample_input[0][0]

    for j in range(1, n):
        dp[0][j] = dp[0][j - 1] + sample_input[0][j]

    for i in range(1, m):
        dp[i][0] = dp[i - 1][0] + sample_input[i][0]

    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = sample_input[i][j] + min(dp[i - 1][j], dp[i][j - 1])

    return dp[m - 1][n - 1]

sample_input_1 = [[1,3,1],[1,5,1],[4,2,1]]
print(min_path_sum(sample_input_1))

sample_input_2 = [[1,2,3],[4,5,6]]
print(min_path_sum(sample_input_2))
