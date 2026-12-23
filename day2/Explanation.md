# Day 2 — TMS data structures

Reference exercises for independent practice. The original full assignment wording has not been verified; sample inputs not previously specified are illustrative.

## 1. Binary search tree
Store numeric category IDs in nodes. Insert smaller values on the left and larger values on the right. Ignore duplicates. Search follows one branch; inorder traversal returns sorted IDs. Insertion and search take O(h) time for tree height h; recursive insertion uses O(h) stack, iterative search O(1) auxiliary space. Traversal takes O(n) time and O(h) stack, excluding O(n) output. A balanced tree has logarithmic height; a skewed tree can have linear height.

## 2. Hashing
Use sets to remember seen and already reported learner IDs. Report each repeated ID once, in order of first repeated occurrence. Expected O(n) time and O(n) auxiliary space. Hash collisions can degrade worst-case performance.

## 3. Prerequisite graph
Represent directed edges from prerequisite to dependent course using an adjacency list. BFS uses a queue; DFS uses recursion. A separate DFS with active and completed sets detects directed cycles. Traversal visits reachable courses, not necessarily all prerequisites of a target. Each traversal takes O(V+E) time and O(V) auxiliary space, excluding graph storage and output. Cycles indicate invalid prerequisite dependencies.

## 4. Two pointers
Given ascending sorted scores, compare the sum at the two ends to target 90. Move the left pointer for a small sum and the right pointer for a large sum. Return one pair of distinct positions or None. O(n) time and O(1) auxiliary space; sorting, if needed, is separate.

## 5. Sliding window
Compute the first three-day attendance average, then subtract the outgoing value and add the incoming value. Return an empty list for invalid window sizes. O(n) time and O(1) auxiliary space excluding output, apart from the initial slice of size k (O(k) temporary space; constant for the required three-day window). Output takes O(n-k+1) space.

## Execution
Run `python day2_tms.py`. See `test_results.txt` for actual expected-versus-observed outputs, including edge cases. These tests were executed in the assistant's Python environment, not the student's computer.
