# Fractional Knapsack: Sort by value/weight ratio descending
def fractional_knapsack(W, items):
    # Each item is (value, weight). Sort by value/weight ratio descending
    items.sort(key=lambda x: x[0] / x[1], reverse=True)
    
    total_value = 0.0
    for value, weight in items:
        if W >= weight:
            # Take the whole item
            W -= weight
            total_value += value
        else:
            # Take the fraction that fits in remaining capacity W
            total_value += value * (W / weight)
            break  # Knapsack is now completely full
            
    return round(total_value, 2)
print(fractional_knapsack(50, [(60, 10), (100, 20), (120, 30)]))  # Output: 240.0