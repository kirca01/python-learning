distances = [5.0, 16.0, 8.0, 10.0, 21.1]

# 1. Print the last three runs
print(distances[-3:])

# 2. Print the two longest runs
sorted_distances = sorted(distances, reverse=True)
print(sorted_distances[:2])

# 3. Create a list of runs longer than 9 km and print it
distances_longer_than_9km = []
for distance in distances:
    if distance > 9:
        distances_longer_than_9km.append(distance)

print(distances_longer_than_9km)

distances_longer_than_9km_second_way = [distance for distance in distances if distance > 9]
print(distances_longer_than_9km_second_way)