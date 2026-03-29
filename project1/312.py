import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np

def visualize_islands_diagonal(original_grid_str):
    """
    Finds and visualizes islands on a grid, considering horizontal,
    vertical, AND diagonal connections.
    """
    # 1. Parse and clean the input grid
    max_len = max(len(row) for row in original_grid_str)
    grid_chars = []
    for row_str in original_grid_str:
        clean_row = row_str.ljust(max_len).replace(' ', 'W')
        grid_chars.append(list(clean_row))

    rows, cols = len(grid_chars), len(grid_chars[0])
    
    # 2. Convert to a numerical grid: W=0, L=1
    grid_nums = np.zeros((rows, cols), dtype=int)
    for r in range(rows):
        for c in range(cols):
            if grid_chars[r][c] == 'L':
                grid_nums[r, c] = 1

    # 3. DFS function to "paint" an island, now including diagonals
    def dfs_paint_island_diagonal(r, c, island_id):
        if r < 0 or c < 0 or r >= rows or c >= cols or grid_nums[r, c] != 1:
            return
        
        grid_nums[r, c] = island_id
        
        # Explore all 8 directions (adjacent + diagonal)
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue # Skip the current cell itself
                dfs_paint_island_diagonal(r + dr, c + dc, island_id)

    # 4. Find and paint each island
    island_count = 0
    current_island_id = 2 
    for r in range(rows):
        for c in range(cols):
            if grid_nums[r, c] == 1:
                island_count += 1
                dfs_paint_island_diagonal(r, c, current_island_id)
                current_island_id += 1
                
    print(f"Found {island_count} connected islands. Generating plot... 🌊🏝️")

    # 5. Create the Matplotlib visualization
    custom_colors = ['#87CEEB', '#CCCCCC', '#34A853', '#F9AB00', '#4285F4']
    cmap = ListedColormap(custom_colors)
    
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.imshow(grid_nums, cmap=cmap, vmin=0, vmax=len(custom_colors)-1)

    ax.set_title(f'Hi Abdul!\nFound {island_count} Islands ', fontsize=16)
    ax.set_xticks(np.arange(-.5, cols, 1), minor=True)
    ax.set_yticks(np.arange(-.5, rows, 1), minor=True)
    ax.grid(which="minor", color="black", linestyle='-', linewidth=2)
    ax.tick_params(which="minor", size=0)
    ax.tick_params(axis='both', which='major', bottom=False, left=False, labelbottom=False, labelleft=False)

    plt.show()

# --- Main execution block ---
if __name__ == "__main__":
    input_grid_str = [
        "LLWWLLL",
        "LWWWWLW",
        "WWWLWWW",
        "LWWLLWL",
    ]
    visualize_islands_diagonal(input_grid_str)