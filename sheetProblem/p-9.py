# 0-1 Knapsack (Space-Optimized 1D DP)
def knapsack_01(W, wt, val):
    dp = [0] * (W + 1)  # dp[w] stores max value for capacity w
    
    for i in range(len(wt)):
        # Loop backwards so each item is picked at most once
        for w in range(W, wt[i] - 1, -1):
            dp[w] = max(dp[w], val[i] + dp[w - wt[i]])
            
    return dp[W]
print(knapsack_01(4, [4, 5, 1], [1, 2, 3]))  # Output: 3