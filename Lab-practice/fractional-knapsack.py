def fractional_knapsack(items, capacity):

    # Sort items by profit/weight ratio in descending order
    items.sort(key=lambda x: x[1] / x[0], reverse=True)

    total_profit = 0

    for weight, profit in items:

        if capacity == 0:
            break

        # Take the complete item if possible
        if weight <= capacity:

            total_profit += profit
            capacity -= weight

        else:
            # Otherwise, take only the required fraction
            fraction = capacity / weight

            total_profit += profit * fraction

            capacity = 0

    return total_profit


items = [
    (10, 60),
    (20, 100),
    (30, 120)
]

capacity = 50

print("Maximum Profit:",
      fractional_knapsack(items, capacity))

