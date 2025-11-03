#Implement closest pair algorithm using divide and conquer

import math

# Function to find distance between two points
def dist(p1, p2):
    return math.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2)

# Brute force for small number of points
def brute_force(points):
    min_d = float('inf')
    pair = None
    for i in range(len(points)):
        for j in range(i+1, len(points)):
            d = dist(points[i], points[j])
            if d < min_d:
                min_d = d
                pair = (points[i], points[j])
    return min_d, pair

# Find closest pair in the strip area
def strip_closest(strip, d):
    min_d = d
    pair = None
    strip.sort(key=lambda p: p[1])  # sort by y
    for i in range(len(strip)):
        for j in range(i+1, len(strip)):
            if (strip[j][1] - strip[i][1]) >= min_d:
                break
            d2 = dist(strip[i], strip[j])
            if d2 < min_d:
                min_d = d2
                pair = (strip[i], strip[j])
    return min_d, pair

# Divide and conquer function
def closest_pair(points):
    n = len(points)
    if n <= 3:
        return brute_force(points)

    mid = n // 2
    mid_point = points[mid]

    left = points[:mid]
    right = points[mid:]

    d_left, pair_left = closest_pair(left)
    d_right, pair_right = closest_pair(right)

    # get smaller distance
    if d_left < d_right:
        d = d_left
        pair = pair_left
    else:
        d = d_right
        pair = pair_right

    # Create strip around middle line
    strip = [p for p in points if abs(p[0] - mid_point[0]) < d]

    d_strip, pair_strip = strip_closest(strip, d)
    if d_strip < d:
        return d_strip, pair_strip
    else:
        return d, pair

# Wrapper function
def find_closest(points):
    points.sort(key=lambda p: p[0])  # sort by x
    return closest_pair(points)

# Example
points = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]

min_dist, pair = find_closest(points)
print("Closest pair:", pair)
print("Minimum distance:", round(min_dist, 3))
