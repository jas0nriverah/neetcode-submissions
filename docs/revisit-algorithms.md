# Revisit Algorithms

Use this page when you want to rebuild a pattern or learn one from scratch. Start with the recognition cue, do the short drill in a blank Python editor, then work through the linked problems in order. Start at the first problem you cannot explain and implement without a hint.

[NeetCode 250 Three Month Study Plan](neetcode-250-study-plan.md)

## How to redo a problem

- **Recall.** Spend two minutes writing the invariant or the state, the stopping rule, and an edge case before you write code.

- **Solve cold.** Code, test, and explain time and space. Mark it **Cold** if you did all four unaided, **Hinted** if you needed a nudge, or **Study** if you needed the walkthrough. Redo Hinted and Study problems in the next week’s review slots. For a Cold solve on a weak pattern, try the next problem in its ladder.

- **Carry one note forward.** Write the cue you missed, the invariant you forgot, or the edge case that broke the code. Keep the note short enough to reread in a minute.

## Sorting

### Insertion merge and quicksort

- **Recognize it.** Insertion sort maintains a sorted prefix and benefits from nearly sorted input. Merge sort splits and combines sorted halves, takes O(n log n) time, and usually uses O(n) auxiliary space for arrays. Quicksort partitions around a pivot, averages O(n log n), and can take O(n²) with consistently poor splits.

- **Drill.** Trace both halves of a merge, then partition a duplicate-heavy input. State the base case and what the partition guarantees about elements on each side.

- **Problems.** [Merge Sorted Array](https://neetcode.io/problems/merge-sorted-array/question?list=neetcode250) → [Sort an Array](https://neetcode.io/problems/sort-an-array/question?list=neetcode250). Redo Sort an Array with merge sort and then randomized-pivot quicksort on separate attempts. [Insertion Sort](https://neetcode.io/courses/dsa-for-beginners/10) · [Merge Sort](https://neetcode.io/courses/dsa-for-beginners/11) · [Quick Sort](https://neetcode.io/courses/dsa-for-beginners/12)

### Counting sort

- **Recognize it.** The keys are integers in a small range. With n keys and range width k, counting and rebuilding costs O(n + k) time and O(k) extra space for the frequency-array version. A negative minimum can be handled with an offset.

- **Drill.** Sort a list containing −2, −2, 0, 1, and −1 using counts, then explain what happens when the range grows much larger than the list.

- **Problems.** [Sort Colors](https://neetcode.io/problems/sort-colors/question?list=neetcode250) with three counts → [Sort an Array](https://neetcode.io/problems/sort-an-array/question?list=neetcode250) with offset counts under a bounded range. [Counting walkthrough](https://neetcode.io/solutions/sort-colors)

### Dutch National Flag

- **Recognize it.** You need three groups in one in-place pass, such as 0, 1, and 2 or values below, equal to, and above a pivot.

- **Drill.** Name the four regions as low, middle, unknown, and high. Explain why a swap from the high end leaves the scan index in place. The Sort Colors version takes O(n) time and O(1) extra space.

- **Problems.** [Sort Colors](https://neetcode.io/problems/sort-colors/question?list=neetcode250) in one pass → [Sort an Array](https://neetcode.io/problems/sort-an-array/question?list=neetcode250) with a three-way quicksort partition on an input heavy with duplicates.

### Heapsort

- **Recognize it.** You want O(n log n) worst-case comparison sorting and O(1) auxiliary space with iterative sift-down.

- **Drill.** Build a max-heap bottom-up in O(n). Swap its root with the last active element, shorten the heap, and sift down. Point to the sorted suffix after every swap.

- **Problems.** [Sort an Array](https://neetcode.io/problems/sort-an-array/question?list=neetcode250) with an in-place max-heap → [Kth Largest Element In An Array](https://neetcode.io/problems/kth-largest-element-in-an-array/question?list=neetcode250) with a size-k min-heap to practice selection. [Your existing merge-sort solution](https://github.com/jas0nriverah/neetcode-submissions/blob/8f1bcc38e7ead339630c624419cd99db9ace6297/Data%20Structures%20%26%20Algorithms/sort-an-array/submission-4.py)

## Binary search and pointer structures

### Binary search

- **Recognize it.** You have sorted data, can identify a sorted half, or can test a condition that switches from false to true.

- **Drill.** Write lower bound and first feasible from memory. Before the loop, state the interval convention and which side still contains the answer. Test one element, duplicates, and an absent target.

- **Problems.** Boundary search [Binary Search](https://neetcode.io/problems/binary-search/question?list=neetcode250) → [Search Insert Position](https://neetcode.io/problems/search-insert-position/question?list=neetcode250) → [Time Based Key Value Store](https://neetcode.io/problems/time-based-key-value-store/question?list=neetcode250). Rotated arrays [Find Minimum In Rotated Sorted Array](https://neetcode.io/problems/find-minimum-in-rotated-sorted-array/question?list=neetcode250) → [Search In Rotated Sorted Array](https://neetcode.io/problems/find-target-in-rotated-sorted-array/question?list=neetcode250) → [Search In Rotated Sorted Array II](https://neetcode.io/problems/search-in-rotated-sorted-array-ii/question?list=neetcode250). Search the answer [Koko Eating Bananas](https://neetcode.io/problems/eating-bananas/question?list=neetcode250) → [Capacity to Ship Packages Within D Days](https://neetcode.io/problems/capacity-to-ship-packages-within-d-days/question?list=neetcode250) → [Split Array Largest Sum](https://neetcode.io/problems/split-array-largest-sum/question?list=neetcode250). [Search Array](https://neetcode.io/courses/dsa-for-beginners/14) · [Search Range](https://neetcode.io/courses/dsa-for-beginners/15)

### Linked lists and fast and slow pointers

- **Recognize it.** You need to preserve links while modifying a list, find a midpoint or cycle, or move a fixed distance ahead of another pointer.

- **Drill.** Draw a three-node list, reverse it, then draw how a dummy head simplifies removing the first node. Trace what happens for an empty list and a one-node list.

- **Problems.** Rewiring [Reverse Linked List](https://neetcode.io/problems/reverse-a-linked-list/question?list=neetcode250) → [Reverse Linked List II](https://neetcode.io/problems/reverse-linked-list-ii/question?list=neetcode250) → [Reverse Nodes In K Group](https://neetcode.io/problems/reverse-nodes-in-k-group/question?list=neetcode250). Fast and slow [Linked List Cycle](https://neetcode.io/problems/linked-list-cycle-detection/question?list=neetcode250) → [Reorder List](https://neetcode.io/problems/reorder-linked-list/question?list=neetcode250) → [Find The Duplicate Number](https://neetcode.io/problems/find-duplicate-integer/question?list=neetcode250). Doubly linked list and map [LRU Cache](https://neetcode.io/problems/lru-cache/question?list=neetcode250) → [LFU Cache](https://neetcode.io/problems/lfu-cache/question?list=neetcode250). [Singly Linked Lists](https://neetcode.io/courses/dsa-for-beginners/5) · [Doubly Linked Lists](https://neetcode.io/courses/dsa-for-beginners/6) · [Fast and Slow Pointers](https://neetcode.io/courses/advanced-algorithms/5)

### Queues and deques

- **Recognize it.** A queue handles arrival order or equal-cost BFS layers. A deque also supports efficient pushes and pops at both ends.

- **Drill.** Implement a ring buffer in Python with a head index and size. Explain wraparound and how full differs from empty. For BFS, mark a node visited when you enqueue it.

- **Problems.** [Implement Queue using Stacks](https://neetcode.io/problems/implement-queue-using-stacks/question?list=neetcode250) → [Design Circular Queue](https://neetcode.io/problems/design-circular-queue/question?list=neetcode250) → [Binary Tree Level Order Traversal](https://neetcode.io/problems/level-order-traversal-of-binary-tree/question?list=neetcode250) → [Rotting Oranges](https://neetcode.io/problems/rotting-fruit/question?list=neetcode250). For a monotone deque, redo [Sliding Window Maximum](https://neetcode.io/problems/sliding-window-maximum/question?list=neetcode250). [Queues](https://neetcode.io/courses/dsa-for-beginners/7)

## Recursion trees and backtracking

### Recursion and tree traversal

- **Recognize it.** The same question can be asked of smaller subtrees. Use preorder for parent-first work, postorder when a parent needs child results, and BFS for depth layers.

- **Drill.** Write the null base case and complete the sentence “This call returns …” before coding. Trace one asymmetric tree recursively and with a stack. For a BFS, trace the queue at the start of each level.

- **Problems.** [Binary Tree Preorder Traversal](https://neetcode.io/problems/binary-tree-preorder-traversal/question?list=neetcode250) → [Maximum Depth of Binary Tree](https://neetcode.io/problems/depth-of-binary-tree/question?list=neetcode250) → [Diameter of Binary Tree](https://neetcode.io/problems/binary-tree-diameter/question?list=neetcode250) → [Binary Tree Maximum Path Sum](https://neetcode.io/problems/binary-tree-maximum-path-sum/question?list=neetcode250). BFS redo [Binary Tree Level Order Traversal](https://neetcode.io/problems/level-order-traversal-of-binary-tree/question?list=neetcode250) → [Binary Tree Right Side View](https://neetcode.io/problems/binary-tree-right-side-view/question?list=neetcode250). [Factorial](https://neetcode.io/courses/dsa-for-beginners/8) · [Iterative DFS](https://neetcode.io/courses/advanced-algorithms/9)

### Binary search trees and tries

- **Recognize it.** BST ordering imposes bounds from every ancestor. A trie branches on the next character and can tell a prefix from a complete word.

- **Drill.** Construct a BST with valid immediate children and a deeper bound violation. Then build a trie for two words where one is a prefix of the other.

- **Problems.** BST [Validate Binary Search Tree](https://neetcode.io/problems/valid-binary-search-tree/question?list=neetcode250) → [Kth Smallest Element In a Bst](https://neetcode.io/problems/kth-smallest-integer-in-bst/question?list=neetcode250) → [Delete Node in a BST](https://neetcode.io/problems/delete-node-in-a-bst/question?list=neetcode250). Trie [Implement Trie Prefix Tree](https://neetcode.io/problems/implement-prefix-tree/question?list=neetcode250) → [Design Add And Search Words Data Structure](https://neetcode.io/problems/design-word-search-data-structure/question?list=neetcode250) → [Word Search II](https://neetcode.io/problems/search-for-word-ii/question?list=neetcode250). [Trie](https://neetcode.io/courses/advanced-algorithms/6)

### Backtracking

- **Recognize it.** You must enumerate configurations and restore choices as you return. A start index controls subsets or combinations, used positions or counts control permutations, and constraint checks prune a search.

- **Drill.** Draw the tree for the input [1, 1, 2]. Identify siblings that would generate duplicates. Explain precisely what you undo after exploring a branch.

- **Problems.** Subsets [Subsets](https://neetcode.io/problems/subsets/question?list=neetcode250) → [Subsets II](https://neetcode.io/problems/subsets-ii/question?list=neetcode250). Combinations [Combination Sum](https://neetcode.io/problems/combination-target-sum/question?list=neetcode250) → [Combination Sum II](https://neetcode.io/problems/combination-target-sum-ii/question?list=neetcode250). Permutations [Permutations](https://neetcode.io/problems/permutations/question?list=neetcode250) → [Permutations II](https://neetcode.io/problems/permutations-ii/question?list=neetcode250). Constraints [Word Search](https://neetcode.io/problems/search-for-word/question?list=neetcode250) → [N Queens](https://neetcode.io/problems/n-queens/question?list=neetcode250) → [Partition to K Equal Sum Subsets](https://neetcode.io/problems/partition-to-k-equal-sum-subsets/question?list=neetcode250). [Subsets](https://neetcode.io/courses/advanced-algorithms/11) · [Combinations](https://neetcode.io/courses/advanced-algorithms/12) · [Permutations](https://neetcode.io/courses/advanced-algorithms/13)

## Priority queues and greedy choices

### Heaps

- **Recognize it.** You need repeated access to the current smallest or largest candidate, a top-k cutoff, or two moving halves of a stream.

- **Drill.** Explain why a size-k min-heap retains the k largest seen so far. For two heaps, keep the lower half’s maximum at or below the upper half’s minimum and keep their sizes within one.

- **Problems.** [Last Stone Weight](https://neetcode.io/problems/last-stone-weight/question?list=neetcode250) → [Kth Largest Element In An Array](https://neetcode.io/problems/kth-largest-element-in-an-array/question?list=neetcode250) → [Single Threaded CPU](https://neetcode.io/problems/single-threaded-cpu/question?list=neetcode250) → [Find Median From Data Stream](https://neetcode.io/problems/find-median-in-a-data-stream/question?list=neetcode250). [Two Heaps](https://neetcode.io/courses/advanced-algorithms/10)

### Greedy

- **Recognize it.** You can justify a choice as safe using an invariant, a reachability argument, or an exchange argument. For interval selection, ask how the chosen interval leaves room for later choices.

- **Drill.** State why the choice preserves a feasible or optimal solution. Try to break it with a small counterexample. For Jump Game, say exactly what the farthest reachable index summarizes after each step.

- **Problems.** [Jump Game](https://neetcode.io/problems/jump-game/question?list=neetcode250) → [Jump Game II](https://neetcode.io/problems/jump-game-ii/question?list=neetcode250) → [Gas Station](https://neetcode.io/problems/gas-station/question?list=neetcode250). Interval selection [Merge Intervals](https://neetcode.io/problems/merge-intervals/question?list=neetcode250) → [Non Overlapping Intervals](https://neetcode.io/problems/non-overlapping-intervals/question?list=neetcode250). Standing redo [Maximum Subarray](https://neetcode.io/problems/maximum-subarray/question?list=neetcode250) by explaining Kadane’s best sum ending here separately from the best sum seen so far. [Kadane’s Algorithm](https://neetcode.io/courses/advanced-algorithms/0)

## Graph algorithms

### DFS BFS and connectivity

- **Recognize it.** DFS explores components or checks reachability. BFS discovers minimum edge counts in an unweighted graph. Union-find tracks connectivity as undirected edges are added.

- **Drill.** Build an adjacency list including isolated nodes, then implement DFS and layer BFS. Implement path compression and union by size for connectivity. For a grid, state what makes a cell eligible to enqueue.

- **Problems.** [Number of Islands](https://neetcode.io/problems/count-number-of-islands/question?list=neetcode250) → [Rotting Oranges](https://neetcode.io/problems/rotting-fruit/question?list=neetcode250) → [Clone Graph](https://neetcode.io/problems/clone-graph/question?list=neetcode250) → [Number of Connected Components In An Undirected Graph](https://neetcode.io/problems/count-connected-components/question?list=neetcode250). Union-find [Redundant Connection](https://neetcode.io/problems/redundant-connection/question?list=neetcode250) → [Accounts Merge](https://neetcode.io/problems/accounts-merge/question?list=neetcode250) → [Min Cost to Connect All Points](https://neetcode.io/problems/min-cost-to-connect-points/question?list=neetcode250) with Kruskal. [Matrix DFS](https://neetcode.io/courses/dsa-for-beginners/29) · [Matrix BFS](https://neetcode.io/courses/dsa-for-beginners/30) · [Adjacency List](https://neetcode.io/courses/dsa-for-beginners/31) · [Union-Find](https://neetcode.io/courses/advanced-algorithms/7)

### Topological sort

- **Prerequisites.** Be able to build a directed adjacency list, compute indegrees, and trace a queue. Start with a chain, an isolated node, and a directed cycle.

- **Drill.** Implement Kahn’s algorithm with edges from prerequisite to dependent. Add every zero-indegree node, process the queue, and explain why processing fewer than all V nodes exposes a cycle. Expect O(V + E) time with adjacency lists.

- **Problems.** [Course Schedule](https://neetcode.io/problems/course-schedule/question?list=neetcode250) for feasibility → [Course Schedule II](https://neetcode.io/problems/course-schedule-ii/question?list=neetcode250) for an order → [Course Schedule IV](https://neetcode.io/problems/course-schedule-iv/question?list=neetcode250) for indirect prerequisites → [Alien Dictionary](https://neetcode.io/problems/foreign-dictionary/question?list=neetcode250) for edges inferred from strings → [Build a Matrix With Conditions](https://neetcode.io/problems/build-a-matrix-with-conditions/question?list=neetcode250) for two independent orders. [Topological Sort](https://neetcode.io/courses/advanced-algorithms/17)

### Shortest paths and spanning trees

- **Recognize it.** Use Dijkstra for shortest paths with nonnegative weights, Prim or Kruskal when minimizing the total cost to connect all nodes, and bounded relaxation when a limit on edges changes the state.

- **Drill.** Explain what the popped heap key means in Dijkstra and why stale entries can be skipped. On a four-node graph, trace Prim’s frontier and Kruskal’s union operations.

- **Problems.** [Network Delay Time](https://neetcode.io/problems/network-delay-time/question?list=neetcode250) → [Path with Minimum Effort](https://neetcode.io/problems/path-with-minimum-effort/question?list=neetcode250) → [Cheapest Flights Within K Stops](https://neetcode.io/problems/cheapest-flight-path/question?list=neetcode250). Spanning trees [Min Cost to Connect All Points](https://neetcode.io/problems/min-cost-to-connect-points/question?list=neetcode250) with both methods → [Find Critical and Pseudo Critical Edges in Minimum Spanning Tree](https://neetcode.io/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/question?list=neetcode250). [Dijkstra’s](https://neetcode.io/courses/advanced-algorithms/14) · [Prim’s](https://neetcode.io/courses/advanced-algorithms/15) · [Kruskal’s](https://neetcode.io/courses/advanced-algorithms/16)

## Dynamic programming

### One dimensional DP

- **Recognize it.** Recursive branches revisit the same subproblem, and one changing index or amount describes the state.

- **Drill.** Write the state in a sentence, give the base cases, write its dependencies, and pick the order that fills them. Solve House Robber with memoization and tabulation from a blank editor.

- **Problems.** [Climbing Stairs](https://neetcode.io/problems/climbing-stairs/question?list=neetcode250) → [House Robber](https://neetcode.io/problems/house-robber/question?list=neetcode250) → [Coin Change](https://neetcode.io/problems/coin-change/question?list=neetcode250) → [Word Break](https://neetcode.io/problems/word-break/question?list=neetcode250). Move to 2-D after you can derive the House Robber recurrence and explain why Coin Change can reuse a denomination. [1-Dimension DP](https://neetcode.io/courses/dsa-for-beginners/32)

### Two dimensional DP and knapsack

- **Prerequisites.** Pass the 1-D drill. Add a second coordinate when you need a row and column, two string positions, an item and a remaining capacity, or two interval endpoints.

- **Drill.** Fill a 3×3 Unique Paths table and a small LCS table. For 0/1 knapsack, walk capacity backward when compressing the table. For unbounded knapsack, explain why walking forward permits reuse.

- **Problems.** Grid [Unique Paths](https://neetcode.io/problems/count-paths/question?list=neetcode250) → [Unique Paths II](https://neetcode.io/problems/unique-paths-ii/question?list=neetcode250) → [Minimum Path Sum](https://neetcode.io/problems/minimum-path-sum/question?list=neetcode250). Strings [Longest Common Subsequence](https://neetcode.io/problems/longest-common-subsequence/question?list=neetcode250) → [Edit Distance](https://neetcode.io/problems/edit-distance/question?list=neetcode250). Knapsack [Partition Equal Subset Sum](https://neetcode.io/problems/partition-equal-subset-sum/question?list=neetcode250) → [Coin Change II](https://neetcode.io/problems/coin-change-ii/question?list=neetcode250) for the reuse variant. Finish with [Burst Balloons](https://neetcode.io/problems/burst-balloons/question?list=neetcode250) as an interval DP stretch. [2-Dimension DP](https://neetcode.io/courses/dsa-for-beginners/33) · [0/1 Knapsack](https://neetcode.io/courses/advanced-algorithms/18) · [Unbounded Knapsack](https://neetcode.io/courses/advanced-algorithms/19) · [LCS](https://neetcode.io/courses/advanced-algorithms/20)

## When you need an extra drill

- **Segment tree.** Build over four values, apply a point update, and trace the segments used for a range sum. The course lesson is followed by its in-lesson exercise. [Segment Tree](https://neetcode.io/courses/advanced-algorithms/8)

- **Bits.** Trace XOR cancellation, clearing the lowest set bit, and the carry when adding two binary numbers. [Single Number](https://neetcode.io/problems/single-number/question?list=neetcode250) → [Counting Bits](https://neetcode.io/problems/counting-bits/question?list=neetcode250) → [Sum of Two Integers](https://neetcode.io/problems/sum-of-two-integers/question?list=neetcode250). [Bit Operations](https://neetcode.io/courses/dsa-for-beginners/34)

- **Hashing.** Use the implementation lesson for the course checkbox and revisit this only if collision handling or identity maps trip you up. [Design HashMap](https://neetcode.io/problems/design-hashmap/question?list=neetcode250) → [Copy List With Random Pointer](https://neetcode.io/problems/copy-linked-list-with-random-pointer/question?list=neetcode250). [Hash Implementation](https://neetcode.io/courses/dsa-for-beginners/27)
