# Greedy: Sort by finish time to leave maximum room for remaining activities
def max_activities(intervals):
    # Sort intervals based on the second element (end time)
    intervals.sort(key=lambda x: x[1])
    
    count = 0
    last_end = -1  # Tracks when the last selected activity finished
    
    for start, end in intervals:
        # If current activity starts after or when the last one ended
        if start >= last_end:
            count += 1          # Select this activity
            last_end = end      # Update finish time
    return count
# Example usage:
print(max_activities([[1, 6], [3, 4], [0, 6], [5, 10], [8, 9]])) 
 # Output: 4