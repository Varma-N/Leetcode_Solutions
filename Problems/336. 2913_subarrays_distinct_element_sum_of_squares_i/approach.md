# Problem 2913: Subarrays Distinct Element Sum of Squares I

## Intuition
The key insight is to leverage the fact that the distinct count of a subarray is defined. By iteratively considering all subarrays of `nums`, we can calculate the sum of squares of distinct counts for each subarray. 

## Approach
1. **Initialization:** 
    - Create a `total_sum` variable to store the cumulative sum of squares. Initialize it to 0. 

2. **Iterating Subarrays:**
    - For each index `i` in the array `nums`:
        - Create a `seen` set to store the distinct elements encountered in the current subarray. 
        - Loop through all possible subarrays starting from index `i` to the end of the array (`j`).
        - For each index `j`, add the element `nums[j]` to the `seen` set. 
        - Calculate the distinct count of the current subarray (`len(seen)`) and square it.
        - Update the `total_sum` by adding the squared count.

3. **Return the Result:**  
    - Return the `total_sum` which represents the sum of the squares of distinct counts of all subarrays.


## Complexity Analysis
* **Time Complexity:** $O(N^2)$
    * The algorithm has a time complexity of $O(N^2)$ due to the nested loop structure, as the number of subarrays grows quadratically with the size of the input array `nums`. 
* **Space Complexity:** $O(1)$ 
    * The space complexity is $O(1)$, as the algorithm uses a constant amount of extra space to store the `seen` set and perform calculations.