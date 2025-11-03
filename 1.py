# Implement Permutation from scratch (do not use inbuilt methods) - For any data type

def get_permutations(data):
    
    items = list(data)
    result = []

    def permute(start):
        
        if start == len(items) - 1:
            result.append(items[:]) 
            return

        
        for i in range(start, len(items)):
            items[start], items[i] = items[i], items[start]  
            permute(start + 1)
            items[start], items[i] = items[i], items[start]  

    permute(0)
    return result


print(get_permutations([2,4,5]))
print(get_permutations("abc"))
