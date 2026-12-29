# Problem 3736: Minimum Moves to Equal Array Elements III

## Intuition
The core idea is to leverage the fact that the difference between the maximum element and each element is the same. We can exploit this to minimize the number of moves.  By iterating through the array, we can incrementally increase the value of each element, ensuring equal values.


## Approach
1. **Initialization:**
    *  `max_num = max(nums)`: Find the maximum value in the input array.
    *  `moves = 0`: Initialize a `moves` counter to keep track of the total moves.

2. **Iteration:**
    * Iterate through each element `i` in the array `nums`:
        *  `moves += max_num - i`:  For each element `i`, calculate the difference between the maximum element `max_num` and `i`. Add this difference to the `moves` count.

3. **Result:**
    * `return moves`: Return the total `moves` count.

## Complexity Analysis
* **Time Complexity:** $O(N)$
    * We iterate through the array `nums` once, resulting in linear time complexity.
* **Space Complexity:** $O(1)$ 
    * We only require a few variables to store the maximum value and the total moves count, resulting in constant space complexity.