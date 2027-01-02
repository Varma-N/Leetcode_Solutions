# Problem 1882: Process Tasks Using Servers

## Intuition
The core idea is to simulate task scheduling with two min-heaps: one for available servers ordered by `(weight, index)` and one for busy servers ordered by `(free_time, weight, index)`. Because task i becomes available at second i, advancing a simulation clock to `max(i, busy_servers[0][0])` when free_servers is empty avoids idle busy-waiting while preserving the tie-breaking rules.

## Approach
1. **Initialization:**
   - Create a `free_servers` list where each element is a tuple `(w, i)`, representing the server's weight and index. 
   - Use `heapq.heapify(free_servers)` to organize the servers into a min-heap based on weight. 

2. **Task Processing:**
   - Initialize `busy_servers` to store the index of currently busy servers. 
   - Initialize `ans` to store the final assignment of tasks.
   - Use a loop to iterate through the `tasks` array.
   - For each task, do the following:
     - Find the next free server using a binary search approach.
     - If a free server is found, assign the task to that server using `heapq.heappop(busy_servers)` and `heapq.heappush(free_servers)`.
     - Otherwise, if no free server is found, wait until a free server becomes available.

3. **Result:**
   - Return `ans` containing the index of the server assigned to each task.


## Complexity Analysis
* **Time Complexity:** $O(N + M)$
    * The time complexity is dominated by the loop iterating through tasks, which takes $O(M)$ time.  
* **Space Complexity:** $O(N + M)$
    * The space complexity is dominated by the `free_servers` and `busy_servers` heaps, which occupy $O(N)$ space.
