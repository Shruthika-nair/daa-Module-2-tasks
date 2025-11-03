# Implement Knapsack problem for 6 items, using brute force methodology (Use Binary representation to represent items in the sack)



weights = [2, 3, 4, 5, 9, 7]
values  = [3, 4, 8, 8, 10, 7]
capacity = 15  

n = len(weights)
max_value = 0
best_combination = None


for i in range(2 ** n):  
    combo = bin(i)[2:].zfill(n)  
    
    total_weight = 0
    total_value = 0
    
   
    for j in range(n):
        if combo[j] == '1':  
            total_weight += weights[j]
            total_value += values[j]
    
    
    if total_weight <= capacity and total_value > max_value:
        max_value = total_value
        best_combination = combo

print("Best combination (binary):", best_combination)
print("Maximum value:", max_value)

print("Items selected:")
for idx, bit in enumerate(best_combination):
    if bit == '1':
        print(f"  Item {idx+1} -> Weight: {weights[idx]}, Value: {values[idx]}")
