# Problem 3551: Minimum Swaps to Sort by Digit Sum

## Intuition
To find the minimum number of swaps needed to sort an array by a custom key (here, the digit sum, with ties broken by the number's value), we first determine where every element belongs in the final sorted order. Once we map each element to its target index, sorting becomes equivalent to decomposing a permutation into disjoint cycles. Every cycle of length $k$ requires $k - 1$ swaps to place all $k$ elements into their target positions, so summing $k - 1$ across all cycles yields the minimum total swaps.

## Approach
1. **Digit Sum Calculation:** Calculate the digit sum for each integer in the input array `nums`. 
2. **Sorting based on Digit Sum:** Sort the integers based on their digit sum in ascending order. 
3. **Iteration and Swaps:** Iterate through the sorted array and use a `visited` array to keep track of visited indices. For each element, if it's not visited and the element is already at the correct position in the sorted array, then continue to the next element. Otherwise, mark the element as visited and find the cycle size. For each cycle, the number of swaps is `cycle_size - 1`
4. **Return Swaps:** Return the total number of swaps required. 

## Complexity Analysis
* **Time Complexity:** $O(N \log N)$
    * Sorting takes $O(N\log N)$ time using the efficient sorting algorithm (e.g., Merge Sort).
* **Space Complexity:** $O(N)$
    * The `visited` array uses $O(N)$ space to track visited indices during the loop.
