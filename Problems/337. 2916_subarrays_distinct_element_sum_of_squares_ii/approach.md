# Problem 2916: Subarrays Distinct Element Sum of Squares II

## Intuition
The solution employs a segment tree data structure to efficiently calculate the distinct counts of subarrays and their squares. By leveraging lazy propagation and updating the segment tree based on new elements and queries, we can compute the sum of squares of distinct counts. 

## Approach
1. **Segment Tree Construction:** A segment tree is constructed with a base node for each subarray. Each node represents the distinct elements in its corresponding subarray and the sum of the squared elements. 
2. **Lazy Propagation:**  The segment tree is built with a lazy propagation technique. Each node stores the sum of its subarray's elements and the squared elements. 
3. **Query and Update:** A query is made to get the sum of squares of distinct count for a given index. When a query is made, the corresponding node is updated and the sum of squares of distinct count for all subarrays is calculated. 
4. **Final Sum:** The final sum of the squares of distinct counts for all subarrays is calculated. 

## Complexity Analysis
* **Time Complexity:** $O(N \log N)$ 
    * The segment tree construction takes $O(N \log N)$ time. 
* **Space Complexity:** $O(N)$ 
    * The space complexity is $O(N)$ to store the segment tree.