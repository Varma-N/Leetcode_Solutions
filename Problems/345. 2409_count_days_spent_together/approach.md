```markdown
# Problem 2409: Count Days Spent Together

## Intuition
Alice and Bob's travel plans are represented by arrival and departure dates. Our goal is to determine the number of days they are both in Rome, specifically during the time period specified by their arrival and departure dates.  To achieve this, we can break down the task into identifying the overlap periods between Alice's and Bob's trips. The overlap can be found by comparing the dates Alice leaves Rome and Bob leaves Rome to determine if they coincide, and the overlap period (in days) is returned.


## Approach
1. **Convert Date Strings to Numbers:** Convert the arrival and departure dates from strings to integers. This is crucial for performing day-by-day comparisons and calculating the duration.

2. **Calculate the Start and End Dates for Alice and Bob:**  
    - `startA`: The starting day for Alice's trip (inclusive) is determined by the arrival date (`arriveAlice`) and calculated using the number of days in the corresponding month (`days_to_days(arriveAlice)`).
    - `endA`: The ending day for Alice's trip (inclusive) is determined by the departure date (`leaveAlice`) and calculated using the number of days in the corresponding month (`days_to_days(leaveAlice)`).
    - `startB`: The starting day for Bob's trip (inclusive) is determined by the arrival date (`arriveBob`) and calculated using the number of days in the corresponding month (`days_to_days(arriveBob)`).
    - `endB`: The ending day for Bob's trip (inclusive) is determined by the departure date (`leaveBob`) and calculated using the number of days in the corresponding month (`days_to_days(leaveBob)`).

3. **Check for Overlap:** Compare the ending dates (`endA` and `endB`) to the starting dates (`startA` and `startB`) to determine if there is overlap in their travel plans. 
    - If `endA < startB` or `endB < startA` (meaning there is no overlap), return 0 days.

4. **Calculate Overlap Days:** If there is overlap, calculate the number of days.  
    - The total number of days in the overlap is calculated by `min(endA, endB) - max(startA, startB) + 1`.

5. **Return the Result:**  The final count of days spent together is the result.


## Complexity Analysis
* **Time Complexity:** $O(M)$ where M is the number of days represented by the input date strings.
    *  The time complexity is linear with the number of days (the number of operations performed is directly proportional to the number of days).

* **Space Complexity:** $O(1)$
    * The code only uses a constant amount of space regardless of the input size.