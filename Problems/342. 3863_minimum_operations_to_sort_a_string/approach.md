# Problem 3863: Minimum Operations to Sort a String

## Intuition
The key idea is to identify the most troublesome subsequences (those whose sorting is difficult) and then utilize the constraints on operations to minimize the total number of changes required. By observing the string's alphabet order and the constraint of one operation per substring, we can strategically sort the string.

## Approach
1. **Initial Check:**  If the entire string is already sorted in non-descending order, we return 0 operations.
2. **Small String Handling:** If the string length is less than or equal to 2, we return -1 as it's not possible to sort it.
3. **Minimum and Maximum:** Find the minimum character (`min_c`) and the maximum character (`max_c`) within the string.
4. **Boundary Conditions:** 
    - If the first character is equal to the minimum character or the last character is equal to the maximum character, we can directly sort the string in ascending order, thus requiring only 1 operation. 
    - If the first character is equal to the maximum character and the last character is equal to the minimum character, and there is only one of each character in the string, we can sort the string in ascending order, requiring 3 operations. 
5. **Minimum Operations:** If neither of the boundary conditions hold true, we can determine the minimum number of operations.  

## Complexity Analysis
* **Time Complexity:** $O(N)$ - We iterate through the string to determine the minimum and maximum characters. 
* **Space Complexity:** $O(1)$ - The algorithm utilizes constant extra space for operations.