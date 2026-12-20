# Problem 3619: Count Islands With Total Value Divisible by K

## Intuition
The solution employs a Depth-First Search (DFS) algorithm to explore connected land cells and determine the number of islands that have a total value divisible by the input `k`. By marking the cells as visited during the exploration, we effectively keep track of the connected land cells and prevent overlapping traversals. 

## Approach
1. **Initialization:**  
    - `m` and `n` represent the dimensions of the input grid.
    - `valid_islands_count` is initialized to zero to keep track of the number of islands with a total value divisible by `k`. 
2. **Iteration over the Grid:**
    - We iterate over each cell in the grid.
3. **Island Exploration (DFS):** 
    - If a cell is not zero, it indicates the presence of land. 
    - The DFS algorithm is implemented using a `stack` to keep track of the cells to be visited.
    - We start at the cell (i, j) and use the four cardinal directions (-1, 0), (1, 0), (0, -1), (0, 1) to explore the neighboring cells. 
    -  If a valid neighbor is found (within the grid and greater than 0) and not already visited, we add the neighboring cell's value to the `island_sum`. 
    - We then add the neighbor to the `stack` to explore the rest of the connected land.
    - Once the entire connected land is explored, we check if the `island_sum` is divisible by `k`. If it is, we increment `valid_islands_count`.
4. **Return:** The function returns `valid_islands_count`, the number of islands with a total value divisible by `k`. 

## Complexity Analysis
* **Time Complexity:** $O(M*N)$ 
    * This is due to the iteration over each cell in the grid. 
* **Space Complexity:** $O(N)$
    * The space complexity is determined by the size of the `stack`, which grows linearly with the size of the grid.