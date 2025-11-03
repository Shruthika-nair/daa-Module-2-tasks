# 0/1 Knapsack using Brute Force (Combinations)


weights = [2, 3, 4, 5, 9, 7]
values  = [3, 4, 8, 8, 10, 7]
capacity = 15  
n = len(weights)

max_value = 0
best_combo = []


def get_combinations(items, r):
    result = []

    def combine(start, path):
        if len(path) == r:
            result.append(path[:])
            return
        for i in range(start, len(items)):
            path.append(items[i])
            combine(i + 1, path)
            path.pop()

    combine(0, [])
    return result


for r in range(1, n + 1):
    combos = get_combinations(list(range(n)), r)
    
    for combo in combos:
        total_weight = sum(weights[i] for i in combo)
        total_value = sum(values[i] for i in combo)
        
        
        if total_weight <= capacity and total_value > max_value:
            max_value = total_value
            best_combo = combo


print("Best item combination (indexes):", best_combo)
print("Maximum value:", max_value)
print("Total weight:", sum(weights[i] for i in best_combo))

print("\nItems selected:")
for i in best_combo:
    print(f"  Item {i+1} -> Weight: {weights[i]}, Value: {values[i]}")
