# Greedy Two-Pointer: Match smallest sufficient cookie to least greedy child
def find_content_children(g, s):
    g.sort()  # Sort children's greed factors
    s.sort()  # Sort cookie sizes
    
    child = 0   # Pointer for children
    cookie = 0  # Pointer for cookies
    
    while child < len(g) and cookie < len(s):
        if s[cookie] >= g[child]:
            child += 1   # Child is satisfied, move to next child
        cookie += 1      # Move to next cookie either way
        
    return child
print(find_content_children([1, 2, 3], [1, 1,2]))  # Output: 1