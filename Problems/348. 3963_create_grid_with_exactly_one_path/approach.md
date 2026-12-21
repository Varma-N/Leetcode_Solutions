# Problem 3963: Create Grid With Exactly One Path

## Intuition
A valid path in a grid can only move to the right or down, starting from the top-left corner. This implies that the grid can be built by progressively adding obstacle cells (#) and free cells (.) from the top-left corner.  To ensure only one valid path exists, we need to use a combination of filling the grid strategically with the '#', '.' and the correct positioning. 


## Approach
1. **Initialization:**
   - We create a list called `res` with a length of `m` (number of rows) initialized with all `'.'`. This represents the starting grid, and it's a key step to the solution. 

2. **Building the Grid:**
   - We use a `for` loop to iterate `m` times. 
   - For each iteration, we append a row of `"#"` to `res` as long as the row is not full. 
   - Then we append a `".` to `res`. 
   - We then continue with the next iteration, and repeat the process. 

3. **Return:**
   - We return the resulting list, `res`.

 
## Complexity Analysis
* **Time Complexity:** $O(m*n)$
    * The time complexity is due to the loop, where we iterate `m` times, and in each iteration we append `n` characters.

* **Space Complexity:** $O(m)$
    * The space complexity is due to the use of `res` list to store the grid in memory.