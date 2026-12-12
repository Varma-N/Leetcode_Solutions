# Problem 1569: Number of Ways to Reorder Array to Get Same BST

## Intuition
The solution employs a recursive approach to construct a BST based on a given permutation.  We leverage the recursive nature of BSTs to count different reorders of the array that yield the same tree structure.

## Approach
1. **Base Case:** If the input array has 0 or 1 elements, there's only one way to reorder it (the array itself). 
2. **Recursive Case:**
   -  Initialize the `root` to the first element of the array.
   -  Create two sub-arrays: `left` and `right`, containing elements less than and greater than the `root` respectively.
   - Recursively calculate the number of ways to reorder `left` and `right` to produce a BST.
   - Multiply the number of ways for `left` and `right` by the number of ways to reorder the `root` element. 
   -  Use modular arithmetic (`% MOD`) to avoid integer overflow and prevent the result from becoming too large.

## Complexity Analysis
* **Time Complexity:** $O(N)$ 
    * The algorithm visits each element in the array once to build the BST. 
* **Space Complexity:** $O(N)$ 
    * The space complexity is dominated by the recursive call stack, which grows linearly with the input size `N`.