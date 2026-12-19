# Problem 1254: Number of Closed Islands

## Intuition
[Provide a brief paragraph explaining the core idea or the "aha!" moment behind the algorithm.]

A closed island is an island surrounded entirely by water (1s). This problem uses a depth-first search (DFS) approach to detect closed islands in a given grid. We first mark all the land on the boundary of the island, then mark the entire island as "closed".


## Approach
1. **Initialization:**
   - Check for empty grid or grid with no elements. Return 0 if so.
   - Determine the number of rows and columns in the grid.

2. **Depth-First Search (DFS):**
   - Define a function `dfs` that takes the row (r) and column (c) as input.
   - **Base Cases:**
      - If the current cell is out of grid boundaries or is water, return.
   - **Marking Land:**
      - If the current cell is land (0), mark it as visited by setting `grid[r][c]` to 1.
   - **Recursive Calls:**
      - Recursively call `dfs` for the adjacent cells in each direction: up, down, left, right.

3. **Counting Closed Islands:**
   - Initialize a counter `closed_islands` to 0.
   - **Outer Loops:**
     - Loop through rows (1 to rows-1), check the boundary cells (0,0,1,1,1,1,1) and start the DFS from there. 
   - **Recursive Call:**
     - If the current cell is land, recursively call `dfs` to mark the entire island as "closed".
   - **Increment Counter:**
     - If a new island is found, increase the `closed_islands` counter.
   - **Return:**
     - Return the `closed_islands` count. 

## Complexity Analysis
* **Time Complexity:** $O(N^2)$ 
    * DFS explores all reachable cells in the grid, and the time complexity is linear with respect to the size of the grid. 

* **Space Complexity:** $O(N)$
    * The space complexity is proportional to the number of cells in the grid, which is linear with respect to the grid size.