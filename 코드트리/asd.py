arr = [[0, 0],
       [2, 3],
       [6, 5],
       [2, 4],
       [3, 2],
       [4, 3],
       [5, 3],
       [4, 2],
       [6, 6],
       [7, 9],
       [10, 8]]

dp = [[0]*21 for _ in range(11)]

for j in range(2, 21) :
    for i in range(1, 10) :
        if j >= arr[i][0] :
            dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - arr[i][0]] + arr[i][1])


print(dp[6][14], dp[6][20], dp[8][12], dp[9][20], dp[10][14])