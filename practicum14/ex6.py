n = int(input())
m = int(input())

graph = {}
distances = {}

for _ in range(m):
    line = input().split()
    city1, city2, dist = line[0], line[1], int(line[2])

    if city1 not in graph:
        graph[city1] = []
    if city2 not in graph:
        graph[city2] = []

    graph[city1].append(city2)
    graph[city2].append(city1)
    distances[(city1, city2)] = dist
    distances[(city2, city1)] = dist

last_line = input().split()
start, end = last_line[0], last_line[1]

visited = {}
for city in graph:
    visited[city] = float('inf')
visited[start] = 0

unvisited = list(graph.keys())

while unvisited:
    current = min(unvisited, key=lambda city: visited[city])
    if visited[current] == float('inf'):
        break

    unvisited.remove(current)

    for neighbor in graph[current]:
        if neighbor in unvisited:
            new_dist = visited[current] + distances[(current, neighbor)]
            if new_dist < visited[neighbor]:
                visited[neighbor] = new_dist

print(visited[end])