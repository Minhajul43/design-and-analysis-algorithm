# Greedy Coin Change: Always subtract the largest coin <= remaining amount
def min_coins(coins, amount):
    coins.sort(reverse=True)  # Sort denominations from largest to smallest
    count = 0
    
    for coin in coins:
        if amount >= coin:
            num = amount // coin   # How many of this coin we can take
            count += num           # Add to total coin count
            amount -= num * coin   # Reduce remaining amount
            
    return count
print(min_coins([1, 2, 5, 10, 20, 50, 100], 73))  # Output: 5 (50+20+20+2+1)