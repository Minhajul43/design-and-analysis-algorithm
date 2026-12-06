# Activity Selection using Greedy Algorithm

def activity_selection(activities):

    # Sort activities according to finishing time
    activities.sort(key=lambda x: x[1])

    selected = []
    last_finish = 0

    for start, finish in activities:

        # Select activity if it does not overlap
        if start >= last_finish:
            selected.append((start, finish))
            last_finish = finish

    return selected


activities = [
    (1, 3),
    (2, 5),
    (4, 6),
    (6, 8),
    (5, 9),
    (10,32),
    (10,13)
]

result = activity_selection(activities)

print("Selected activities:", result)
print("Maximum activities:", len(result))