from collections import deque

def bfs(graph, start_node):
    """
    Performs a Breadth-First Search on a graph.

    Args:
        graph (dict): The graph represented as an adjacency list.
        start_node: The node to begin the search from.

    Returns:
        list: A list of nodes in the order they were visited.
    """
    if start_node not in graph:
        return []

    visited = set()         # To keep track of visited nodes
    queue = deque([start_node]) # Initialize queue with the start node
    visited.add(start_node)
    
    traversal_order = []

    while queue:
        # Dequeue a vertex from the front of the queue
        current_node = queue.popleft()
        traversal_order.append(current_node)

        # Get all adjacent vertices of the dequeued vertex
        for neighbor in graph.get(current_node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return traversal_order

# Example graph from the walkthrough
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'E'],
    'D': ['B'],
    'E': ['C','F'],
    'F': ["h"],
    "h":[]
}

# Run BFS starting from node 'A'
visited_nodes = bfs(graph, 'E')
print(f"BFS Traversal Order: {visited_nodes}") 
# Output: BFS Traversal Order: ['A', 'B', 'C', 'D', 'E']