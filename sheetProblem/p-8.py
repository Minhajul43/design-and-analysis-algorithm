# Fractional Knapsack variant with separate weight and price lists
def max_spice_value(C, kg, price):
    # Pair items with their unit price (price / kg)
    spices = [(price[i] / kg[i], kg[i]) for i in range(len(kg))]
    spices.sort(reverse=True)  # Highest unit price first
    
    ans = 0.0
    for unit_price, available_kg in spices:
        take = min(C, available_kg)
        ans += take * unit_price
        C -= take
        if C == 0:
            break
    return ans
print(max_spice_value(15, [10, 20], [60, 100]))  # Output: 85.