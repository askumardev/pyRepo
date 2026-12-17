# Graph represented with an adjacency list

graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"],
}

for vertex, neighbors in graph.items():
    print(vertex, "->", neighbors)

# python3 Basics/data_structures/algorithms/graphs/01_graph_adjacency_list.py
