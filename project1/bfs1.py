from collections import deque

def bfs_component(graph, start_node, visited):
    """
    Performs a standard BFS on a single connected component and
    updates the master 'visited' set.

    Args:
        graph (dict): The entire graph as an adjacency list.
        start_node: The starting node for this component's traversal.
        visited (set): The master set of all visited nodes in the graph.

    Returns:
        list: A list of nodes belonging to this single component.
    """
    if start_node in visited:
        return []

    component = []
    queue = deque([start_node])
    visited.add(start_node)

    while queue:
        node = queue.popleft()
        component.append(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return component


def bfs_for_disjoint_graph(graph):
    """
    Traverses all components of a potentially disjoint graph using BFS.

    Args:
        graph (dict): The graph as an adjacency list.

    Returns:
        list: A list of lists, where each inner list contains the nodes
              of a single connected component.
    """
    visited = set()
    all_components = []

    # Loop through every node in the graph
    for node in graph:
        # If a node hasn't been visited, it's the start of a new component
        if node not in visited:
            # Explore this new component
            component = bfs_component(graph, node, visited)
            all_components.append(component)
    
    return all_components


# --- Main execution block ---
if __name__ == "__main__":
    # A graph with three separate components:
    # 1. {0, 1, 2}
    # 2. {3, 4}
    # 3. {5} (an isolated node)
    disjoint_graph = {
        0: [1, 2],
        1: [0, 2],
        2: [0, 1],
        3: [4],
        4: [3],
        5: []
    }

    components = bfs_for_disjoint_graph(disjoint_graph)

    print(f"Found {len(components)} connected components:")
    for i, comp in enumerate(components):
        print(f"  Component {i+1}: {comp}")
    