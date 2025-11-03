#Solve travelling salesman problem with 5 cities, use brute force methodology


dist = [
    [0, 2, 9, 10, 7],
    [1, 0, 6, 4, 3],
    [15, 7, 0, 8, 3],
    [6, 3, 12, 0, 11],
    [9, 7, 5, 13, 0]
]

n = len(dist)
cities = list(range(n))
best_route = None
min_cost = float('inf')


def get_permutations(items):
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

all_routes = get_permutations(cities[1:])

for route in all_routes:
    current_route = [0] + route + [0]
    cost = 0
    for i in range(len(current_route) - 1):
        cost += dist[current_route[i]][current_route[i + 1]]
    if cost < min_cost:
        min_cost = cost
        best_route = current_route[:]


print("Shortest route:", best_route)
print("Minimum cost:", min_cost)
