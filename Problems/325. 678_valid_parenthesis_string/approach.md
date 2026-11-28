# Problem 678: Valid Parenthesis String

## Intuition
The core idea is to use a two-pointer approach to keep track of the minimum and maximum number of open parentheses at any given point. By comparing these pointers, we can determine if the string is valid.

## Approach
1. **Initialization:** 
    - `min_open`:  Keeps track of the minimum number of open parentheses.
    - `max_open`:  Keeps track of the maximum number of open parentheses.
    - Both are initialized to 0.

2. **Iteration:**
    - Loop through each character (`i`) in the string `s`:
        - If `i` is an opening parenthesis `(`:
            - Increment both `min_open` and `max_open` to indicate we have encountered a new opening parenthesis.
        - If `i` is a closing parenthesis `)`: 
            - Decrement both `min_open` and `max_open` to indicate we've encountered a closing parenthesis.
        - If `i` is a star '*' : 
            - We need to determine if we should increment `min_open` or `max_open`. 
            - If we need to adjust `min_open` to keep it within the valid range.

3. **Validity Check:**
    - If `max_open` becomes negative, it means we've encountered more closing parentheses than opening ones, and the string is invalid. Return `False`.
    - If `min_open` becomes negative before encountering a closing parenthesis, we need to adjust `min_open` to 0.
    - Finally, if `min_open` equals 0 at the end of the loop, it indicates a valid string and return `True`
 


## Complexity Analysis
* **Time Complexity:** $O(N)$
    * We iterate through the string `s` once to check the validity of each character, resulting in a linear time complexity.
* **Space Complexity:** $O(1)$
    * We use a constant amount of space to store the `min_open`, `max_open`, and `i`.