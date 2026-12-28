# Problem 462: Minimum Moves to Equal Array Elements II

## Intuition
The core idea is to first sort the array. This creates a pattern where the median of the array is the "pivot" element.  By using the median as the pivot, we can move through the array and make each element equal to the median. The moves are simply the difference between each element and the median.

## Approach
1. **Sorting:** The first step is to sort the input array `nums` using the built-in `sort` method. This crucial step forms the basis for the efficient solution. 
2. **Median as Pivot:** The median of the sorted array is the pivot. This choice is essential for efficiently achieving a uniform array.
3. **Calculating Moves:** We iterate through the array. For each element `num` in the array:
    * We calculate the absolute difference between `num` and the median. 
    * The calculated difference is added to the total number of moves (`moves`).
4. **Result:** The final value of `moves` represents the minimum number of moves required to equalize the array elements.

## Complexity Analysis
* **Time Complexity:** $O(N log N)$ 
    * Sorting the array takes $O(N log N)$ time. 
* **Space Complexity:** $O(1)$
    * We use a constant amount of extra space for variables and operations.