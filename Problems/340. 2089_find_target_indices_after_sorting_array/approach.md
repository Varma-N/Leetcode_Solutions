# Problem 2089: Find Target Indices After Sorting Array

## Intuition
The algorithm leverages the fact that after sorting the array in non-decreasing order, finding the target indices becomes straightforward.  This is because the sorted array guarantees that the target values will be at their exact positions when compared to their sorted counterparts. By simply iterating through the sorted array and checking for target values, we can efficiently identify the target indices.

## Approach
1. **Sorting:**
   - The input array `nums` is sorted in non-decreasing order using `nums.sort()`. This step is crucial for the subsequent search for target indices.

2. **Index Search:**
   -  We iterate through the sorted array using a `for` loop and a `range` function. 
   - For each index `i` in the `nums` array:
      - `if nums[i] == target:`: Check if the current element (`nums[i]`) matches the `target` value. 
      - If a match is found: `res.append(i)`:  Append the index `i` to the `res` list. 

3. **Return Result:**
   - Finally, the `res` list, containing the target indices of `nums` after sorting, is returned.

## Complexity Analysis
* **Time Complexity:** $O(N \log N)$ 
    * The sorting operation `nums.sort()` has a time complexity of $O(N \log N)$, where `N` is the size of the array. 
    * The index search loop iterates over the array once.
* **Space Complexity:** $O(1)$
    * We only use a constant amount of additional space for storing the result (`res`) list, regardless of the input array size.