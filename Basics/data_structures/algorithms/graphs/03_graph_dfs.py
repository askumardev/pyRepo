# Depth-first graph traversal

def depth_first_search(graph, start, visited=None):
    if visited is None:
        visited = set()

    if start not in visited:
        print(start, end=" ")
        visited.add(start)
        for neighbor in graph[start]:
            depth_first_search(graph, neighbor, visited)


graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"],
}

depth_first_search(graph, "A")
print()

# python3 Basics/data_structures/algorithms/graphs/03_graph_dfs.py
