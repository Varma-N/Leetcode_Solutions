```markdown
# Problem 856: Score of Parentheses

## Intuition
The core idea is to use a stack to keep track of the score of the parentheses. Each opening parenthesis pushes the current score onto the stack, and each closing parenthesis pops the score and adds it to the inner score. The final score is the sum of the inner and outer scores.  

## Approach
1. **Initialization**: 
    *  Initialize a `stack` to store the scores.
    * Initialize `current_score` to 0 to keep track of the score of the current parenthesis.

2. **Iteration**: 
    *  Iterate through each character `i` in the string `s`.
    * **Opening Parenthesis (`(`):**  
        * Push the `current_score` onto the `stack`.  
        * Reset `current_score` to 0.
    * **Closing Parenthesis (`)`):**
        * **If `current_score` is 0:** 
            * Set `inner_score` to 1 (since a single closing parenthesis does not change the score). 
        * **Else:**
            * Set `inner_score` to 2 * `current_score` (because we're looking at a balanced parenthesis)
        * **Calculate outer_score**: Pop the top element from the `stack` (`outer_score`).
        * **Calculate current_score:** Sum `inner_score` and `outer_score` and store it. 

3. **Return:**  
    *  Return `current_score`.


## Complexity Analysis
* **Time Complexity:**  $O(N)$
    * The algorithm iterates through the string `s` once, performing constant-time operations for each character.
* **Space Complexity:** $O(N)$
    * The `stack` stores the scores and the space used depends on the number of elements added to the `stack` during the iteration.