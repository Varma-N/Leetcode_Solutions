# Problem 3644: Maximum K to Sort a Permutation

## Intuition
[A key idea is that sorting a permutation can be achieved by finding the common values of pairs and then using bitwise AND to determine if a swap can be made. The bitwise AND operation is crucial for efficiently determining if two values meet the criteria for swapping]

## Approach
1. **Initialization:** 
    * `k = -1`:  Initialize `k` to -1 to indicate no swap allowed. This will change as we iterate through the array. 
2. **Iteration:** 
    * `for i, val in enumerate(nums):`: Iterate over the input `nums` array using `enumerate` to get both index `i` and value `val`.
3. **Condition Check:**
    * `if val != i:`: Check if the current value `val` is different from its index `i`.
4. **Bitwise AND for Swap:**
    * `if k == -1:`: If `k` is still -1 (no swaps done), the first value encountered is assigned to `k` as a possible swap.
    * `else:`: If not, it means a valid swap is possible, and we perform a bitwise AND operation between `k` and the current `val`. If the bitwise AND results in a non-zero value, it means that the current `val` can be swapped to achieve a sorted order.
    * `k &= val`: Use the bitwise AND operation to update `k` based on the current value.

5. **Result:**
    *  `return k if k != -1 else 0`: Return `k` if it's not -1 (meaning a valid swap was found) and return 0 otherwise (meaning no valid swap was found) 

## Complexity Analysis
* **Time Complexity:** $O(N)$ - The algorithm iterates through the array once.
    * The inner loop of the `for` loop performs a constant-time operation of checking if the current value is different from its index, and performing bitwise AND operation in the `else` block. 
* **Space Complexity:** $O(1)$ - We are using constant amount of extra space, which is independent of the size of the input array.