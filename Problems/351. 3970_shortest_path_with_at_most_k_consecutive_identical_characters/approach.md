# Problem 3970: Shortest Path With At Most K Consecutive Identical Characters

## Intuition
The key idea is to use a priority queue to store nodes and their distances to the target node, with the distance being a weighted sum of edges plus the length of the path.  We maintain a list of connected nodes, and we calculate the distance to the target node while simultaneously exploring different paths. The priority queue allows us to prioritize nodes that have shorter distances, which helps us find the shortest path faster.

## Approach
1. **Initialization:**
   - Create an adjacency list `graph` to represent the graph, where `graph[i]` stores a list of neighbors for node `i`.
   - Initialize the `dist` array, with `dist[i][k]` representing the minimum total edge weight from node `i` to node `n-1` such that the length of the path is at most `k` consecutive identical characters.
   -  The `dist` array is initialized with `float('inf')` to signify the initial infinite distance. 
   -  Initialize the priority queue `pq` with the starting node `0` and its initial distance `0`.
   
2. **Iterative Exploration:**
   -  While the priority queue is not empty:
      -  Extract the node with the minimum distance (`d`, `u`, `count`) from the priority queue using `heapq.heappop(pq)`.
      -  If we have reached the target node (`u == n - 1`), return the current distance `d`. 
      -  If the current distance `d` is greater than the previously stored distance `dist[u][count]`, we ignore this path and continue. 
      -  For each neighbor `v` of `u` in the graph:
          -  If `labels[u]` is equal to `labels[v]` (meaning consecutive identical characters), calculate the new `new_count` as `count + 1`.
          -  Otherwise, set `new_count` to `1` since we have a different character. 
          -  If `new_count` is less than or equal to `k`:
              -  If the distance `d + w` (sum of edge weight and path length) is less than the previously stored `dist[v][new_count]`, update `dist[v][new_count]` with `d + w` and add `(d + w, v, new_count)` to the priority queue.

3. **Result:**
   - If no valid path was found, return -1.  

## Complexity Analysis
* **Time Complexity:** $O(N * K * log(N))$, where N is the number of nodes and K is the maximum allowed consecutive identical characters.  We explore all possible paths, each path has a maximum length of `N`.
* **Space Complexity:** $O(N)$ for the `dist` array, and $O(N * K)$ for the priority queue.