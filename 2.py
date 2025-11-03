#Implement Cominations from scratch (do not use inbuilt methods) ) - For any data type

def get_combinations(data, r):
    items = list(data)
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

:
print(get_combinations([1, 2, 3], 2))
print(get_combinations("abc", 2))
