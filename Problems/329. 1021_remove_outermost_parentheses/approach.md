# Problem 1021: Remove Outermost Parentheses

## Intuition
The solution leverages the fact that we can remove outermost parentheses in a string by counting parentheses occurrences. The key insight is that we need to track the depth of the nesting parentheses. By keeping track of the depth of the nesting, we can determine which parentheses to keep and which to remove. 


## Approach
1. **Initialization:**  We initialize an empty list `result` to store the characters of the result string. We initialize a `depth` counter to 0 to track the nesting level.
2. **Iteration:**  We iterate through each character (`char`) in the input string `s`:
   * **Opening Parenthesis (`(`):**  
      - If the character is an opening parenthesis:
        - If `depth` is greater than 0 (meaning we are not at the outermost parentheses level), append the opening parenthesis to the `result` list.
        - Increment `depth` by 1.
   * **Closing Parenthesis (`)`):**
      - If the character is a closing parenthesis:
        - If `depth` is greater than 0 (meaning we are not at the outermost parentheses level), append the closing parenthesis to the `result` list.
        - Decrement `depth` by 1. 
3. **Return:** After processing the entire string, join the characters in the `result` list into a single string and return it. 


## Complexity Analysis
* **Time Complexity:**  $O(N)$ 
    * The code iterates through the string once, and the time complexity is determined by the number of characters in the string. 
* **Space Complexity:**  $O(N)$ 
    * The `result` list stores the characters of the string and its size grows linearly with the input size.