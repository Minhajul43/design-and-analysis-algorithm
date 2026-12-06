def knapsack(weights, profits, capacity):

    n = len(weights)

    # Create a DP table initialized with zero
    dp = [[0] * (capacity + 1)
          for _ in range(n + 1)]

    # Consider each item
    for i in range(1, n + 1):

        weight = weights[i - 1]
        profit = profits[i - 1]

        for w in range(capacity + 1):

            # Option 1: Exclude the current item
            dp[i][w] = dp[i - 1][w]

            # Option 2: Include the current item
            if weight <= w:

                include = profit + dp[i - 1][w - weight]

                # Choose the maximum profit
                dp[i][w] = max(dp[i][w], include)

    return dp[n][capacity]


weights = [1, 2, 3]
profits = [10, 15, 40]

capacity = 5

print("Maximum Profit:",
      knapsack(weights, profits, capacity))