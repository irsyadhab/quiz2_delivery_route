import heapq


def dijkstra(graph, start, end):

    # Distance from start node
    distances = {
        node: float('inf')
        for node in graph
    }

    distances[start] = 0

    # Previous node tracker
    previous = {
        node: None
        for node in graph
    }

    # Priority queue
    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(priority_queue)

        # Skip outdated queue entries
        if current_distance > distances[current_node]:
            continue

        # Explore neighbors
        for neighbor, weight in graph[current_node].items():

            distance = current_distance + weight

            # Found shorter path
            if distance < distances[neighbor]:

                distances[neighbor] = distance
                previous[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (distance, neighbor)
                )

    # Reconstruct shortest path
    path = []

    current = end

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    # Handle unreachable destination
    if path[0] != start:
        return [], float('inf')

    return path, distances[end]