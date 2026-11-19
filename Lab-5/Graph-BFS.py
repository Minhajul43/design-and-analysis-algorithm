from collections import deque

WHITE = 0
GRAY = 1
BLACK = 2


def print_matrix(graph):
    vertices = len(graph)

    print("\nAdjacency Matrix:")
    print("   " + " ".join(str(i) for i in range(vertices)))

    for i, row in enumerate(graph):
        print(f"{i}: " + " ".join(str(value) for value in row))


def bfs_color(graph, start_vertex):
    vertices = len(graph)
    color = [WHITE] * vertices
    distance = [-1] * vertices
    queue = deque()

    # Discover and enqueue the starting vertex.
    color[start_vertex] = GRAY
    distance[start_vertex] = 0
    queue.append(start_vertex)

    traversal = []

    while queue:
        current_vertex = queue.popleft()
        traversal.append(current_vertex)

        # Check each possible neighbor.
        for neighbor in range(vertices):
            if graph[current_vertex][neighbor] == 1 and color[neighbor] == WHITE:
                color[neighbor] = GRAY
                distance[neighbor] = distance[current_vertex] + 1
                queue.append(neighbor)

        # All neighbors have now been checked.
        color[current_vertex] = BLACK

    print("\nBFS Traversal:", " ".join(map(str, traversal)))
    print(f"\nResults from Starting Node {start_vertex}:")

    for vertex in range(vertices):
        if distance[vertex] == -1:
            print(f"Node {vertex} -> Distance: Unreachable | Color: WHITE")
        else:
            print(f"Node {vertex} -> Distance: {distance[vertex]} | Color: BLACK")


def main():
    max_vertices = 100

    vertices = int(input(f"Enter number of vertices (max {max_vertices}): "))
    if not 1 <= vertices <= max_vertices:
        print(f"Number of vertices must be between 1 and {max_vertices}.")
        return

    edges = int(input("Enter number of edges: "))
    if edges < 0:
        print("Number of edges cannot be negative.")
        return

    graph = [[0] * vertices for _ in range(vertices)]

    print(f"Enter edges as source destination, using vertices 0 to {vertices - 1}:")

    for edge_number in range(edges):
        while True:
            try:
                u, v = map(
                    int,
                    input(f"Edge {edge_number + 1}: ").split()
                )
            except ValueError:
                print("Please enter two whole numbers, such as: 0 2")
                continue

            if 0 <= u < vertices and 0 <= v < vertices:
                graph[u][v] = 1
                graph[v][u] = 1  # Remove this line for a directed graph.
                break

            print("Invalid vertex. Enter both vertices within the allowed range.")

    print_matrix(graph)

    try:
        start_vertex = int(input("\nEnter starting vertex: "))
    except ValueError:
        print("Starting vertex must be a whole number.")
        return

    if 0 <= start_vertex < vertices:
        bfs_color(graph, start_vertex)
    else:
        print("Invalid starting vertex.")


if __name__ == "__main__":
    main()