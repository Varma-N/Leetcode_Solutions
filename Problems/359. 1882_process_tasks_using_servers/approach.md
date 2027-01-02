# Problem 1882: Process Tasks Using Servers

## Intuition
[Provide a brief paragraph explaining the core idea or the "aha!" moment behind the algorithm. For example: The core idea is to utilize a task queue and dynamically assign tasks to servers based on their weights. The algorithm leverages a heap data structure to efficiently select the best servers for each task.]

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