# prims.py
import heapq

def prims_algorithm(graph, start_node):
    """
    Finds the Minimum Spanning Tree (MST) of a graph using Prim's algorithm.

    Args:
        graph (dict): A dictionary representing the graph as an adjacency list.
                      Format: { 'node': [('neighbor', weight), ...], ... }
        start_node: The node to start the algorithm from.

    Returns:
        tuple: A tuple containing the set of edges in the MST and the total cost.
               Returns (None, 0) if the graph is not connected or the start
               node is invalid.
    """
    if start_node not in graph:
        print("Error: Start node not in graph.")
        return None, 0

    mst = set()  # The set of edges in the Minimum Spanning Tree
    visited = {start_node}  # Set of vertices already in the MST
    
    # The priority queue stores tuples of (weight, start_node, end_node)
    edges = [
        (weight, start_node, neighbor)
        for neighbor, weight in graph[start_node]
    ]
    heapq.heapify(edges) # Turn the list into a min-heap

    total_cost = 0

    # Loop until the MST includes all vertices
    while edges and len(visited) < len(graph):
        # 1. Get the edge with the smallest weight
        weight, u, v = heapq.heappop(edges)

        # 2. If the destination vertex is already visited, skip it
        if v in visited:
            continue

        # 3. Add the new vertex and edge to the MST
        visited.add(v)
        mst.add((u, v, weight))
        total_cost += weight

        # 4. Add all outgoing edges from the newly added vertex to the heap
        for neighbor, next_weight in graph[v]:
            if neighbor not in visited:
                heapq.heappush(edges, (next_weight, v, neighbor))
    
    # Check if the MST spans all vertices (i.e., the graph is connected)
    if len(visited) != len(graph):
        print("Warning: Graph is not connected. MST could not be formed.")
        return None, 0

    return mst, total_cost


# --- Main execution block ---
if __name__ == "__main__":
    # Example weighted, undirected graph
    # (Note: for an undirected graph, you must define edges in both directions)
    example_graph = {
        'A': [('B', 2), ('D', 5)],
        'B': [('A', 2), ('C', 4), ('D', 1)],
        'C': [('B', 4), ('D', 3)],
        'D': [('A', 5), ('B', 1), ('C', 3)]
    }

    mst_edges, cost = prims_algorithm(example_graph, 'A')

    if mst_edges:
        print("Minimum Spanning Tree (Edges):")
        for u, v, weight in mst_edges:
            print(f"  {u} - {v} (weight: {weight})")
        print(f"\nTotal Cost of MST: {cost}")
        # Expected Output: Total Cost of MST: 6
        # The edges should be (A,B,2), (B,D,1), (D,C,3) or some equivalent set