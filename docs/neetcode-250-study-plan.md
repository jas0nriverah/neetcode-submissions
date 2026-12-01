# NeetCode 250 Three Month Study Plan

Finish the NeetCode 250 by **February 22, 2027**. Keep **February 23–28** for catch-up and cold attempts. Study **90–120 minutes on six days a week**. The plan schedules 185 problems based on the 65 with matching GitHub submissions. Use your signed-in NeetCode dashboard to reconcile any additional solves or synced attempts marked unsolved. [NeetCode 250](https://neetcode.io/practice/practice/neetcode250) · [Your submissions](https://github.com/jas0nriverah/neetcode-submissions)

## How to use each session

1. **Recall for 5–10 minutes.** Write the invariant, the recurrence, or the data-structure rule from memory.

2. **Follow the video cue.** A course lesson goes before practice. A walkthrough goes after your first attempt, and you can limit it to the part you need.

3. **Attempt the listed problems in order.** Aim for roughly 25 minutes before a hint on a medium and up to 40 minutes on a hard. If the session reaches 120 minutes, move unfinished work to your flex day and keep the prerequisite order.

4. **Log the result.** Check off accepted solves. Also mark them in your notes as Cold, Hinted, or Study. In the next week’s redo slots, prioritize any prerequisite you could not derive. A redo counts toward recall practice.

The usual week has **16 new problems and two redos**. The first 11 weeks account for 176 new problems. Week 12 has nine, and the last six days are reserved. Work through graph traversal before topological sort, learn the heap and union-find before weighted graph algorithms, and pass the 1-D DP check before 2-D DP. [Revisit Algorithms](revisit-algorithms.md)

## Daily schedule

### Week 1 Sorting and graph foundations

**Dec 1–Dec 7** · 16 new · pacing checkpoint 81/250

**Tue Dec 1**

**After your attempt** [Sort Colors walkthrough](https://www.youtube.com/watch?v=4xbWSRZHqac)

**Practice.** Count the three values first, then implement one-pass Dutch National Flag.

- [ ] [Sort Colors](https://neetcode.io/problems/sort-colors/question?list=neetcode250)
- [ ] [Longest Common Prefix](https://neetcode.io/problems/longest-common-prefix/question?list=neetcode250)
- [ ] [Search Insert Position](https://neetcode.io/problems/search-insert-position/question?list=neetcode250)

**Wed Dec 2**

**Watch before** [Hash Implementation](https://neetcode.io/courses/dsa-for-beginners/27) · 29 min

**Practice.** Trace collision handling and the amortized queue transfer. For Koko, state the monotone predicate.

- [ ] [Design HashMap](https://neetcode.io/problems/design-hashmap/question?list=neetcode250)
- [ ] [Implement Queue using Stacks](https://neetcode.io/problems/implement-queue-using-stacks/question?list=neetcode250)
- [ ] **Redo** [Koko Eating Bananas](https://neetcode.io/problems/eating-bananas/question?list=neetcode250)

**Thu Dec 3**

**Watch before** [Intro to Graphs](https://neetcode.io/courses/dsa-for-beginners/28) · 22 min

**Practice.** Identify implicit neighbors, directed in/out degree, and custom ordering.

- [ ] [Island Perimeter](https://neetcode.io/problems/island-perimeter/question?list=neetcode250)
- [ ] [Find the Town Judge](https://neetcode.io/problems/find-the-town-judge/question?list=neetcode250)
- [ ] [Verifying An Alien Dictionary](https://neetcode.io/problems/verifying-an-alien-dictionary/question?list=neetcode250)

**Fri Dec 4**

**Watch before** [Matrix DFS](https://neetcode.io/courses/dsa-for-beginners/29) · 22 min

**Practice.** Write the visited rule before DFS and compare component marking with border-first traversal.

- [ ] [Number of Islands](https://neetcode.io/problems/count-number-of-islands/question?list=neetcode250)
- [ ] [Max Area of Island](https://neetcode.io/problems/max-area-of-island/question?list=neetcode250)
- [ ] [Surrounded Regions](https://neetcode.io/problems/surrounded-regions/question?list=neetcode250)

**Sat Dec 5**

**Watch before** [Matrix BFS](https://neetcode.io/courses/dsa-for-beginners/30) · 14 min

**Practice.** Start the queue with all sources. For square root, trace the last feasible candidate.

- [ ] [Rotting Oranges](https://neetcode.io/problems/rotting-fruit/question?list=neetcode250)
- [ ] [Walls And Gates](https://neetcode.io/problems/islands-and-treasure/question?list=neetcode250)
- [ ] [Sqrt(x)](https://neetcode.io/problems/sqrtx/question?list=neetcode250)

**Sun Dec 6**

**Watch before** [Adjacency List](https://neetcode.io/courses/dsa-for-beginners/31) · 20 min

**Practice.** Build an adjacency list from edges and explain what each BFS layer means.

- [ ] [Clone Graph](https://neetcode.io/problems/clone-graph/question?list=neetcode250)
- [ ] [Number of Connected Components In An Undirected Graph](https://neetcode.io/problems/count-connected-components/question?list=neetcode250)
- [ ] **Redo** [Binary Tree Level Order Traversal](https://neetcode.io/problems/level-order-traversal-of-binary-tree/question?list=neetcode250)

**Mon Dec 7 · Flex or rest**

Finish carryover. Skip the extra work when you are on pace.

**Check before moving on.** Given an edge list, build the adjacency list and trace DFS and a BFS queue on a graph with an isolated node. If either trace is shaky, redo Clone Graph before Topological Sort.

### Week 2 Dependencies and connectivity

**Dec 8–Dec 14** · 16 new · pacing checkpoint 97/250

**Tue Dec 8**

**Watch before** [Topological Sort](https://neetcode.io/courses/advanced-algorithms/17) · 30 min

**Practice.** Build prerequisite-to-course edges, then use Kahn’s queue for both cycle detection and ordering.

- [ ] [Course Schedule](https://neetcode.io/problems/course-schedule/question?list=neetcode250)
- [ ] [Course Schedule II](https://neetcode.io/problems/course-schedule-ii/question?list=neetcode250)
- [ ] [Merge Strings Alternately](https://neetcode.io/problems/merge-strings-alternately/question?list=neetcode250)

**Wed Dec 9**

**After your attempt** [Course Schedule IV walkthrough](https://www.youtube.com/watch?v=cEW05ofxhn0)

**Practice.** Track indirect prerequisites. Use inclusion–exclusion for the separate prefix-sum problem.

- [ ] [Course Schedule IV](https://neetcode.io/problems/course-schedule-iv/question?list=neetcode250)
- [ ] [Range Sum Query 2D Immutable](https://neetcode.io/problems/range-sum-query-2d-immutable/question?list=neetcode250)
- [ ] [Valid Palindrome II](https://neetcode.io/problems/valid-palindrome-ii/question?list=neetcode250)

**Thu Dec 10**

**Watch before** [Union-Find](https://neetcode.io/courses/advanced-algorithms/7) · 20 min

**Practice.** Implement path compression and union by size. For Jump Game, explain the farthest reachable index.

- [ ] [Graph Valid Tree](https://neetcode.io/problems/valid-tree/question?list=neetcode250)
- [ ] [Redundant Connection](https://neetcode.io/problems/redundant-connection/question?list=neetcode250)
- [ ] **Redo** [Jump Game](https://neetcode.io/problems/jump-game/question?list=neetcode250)

**Fri Dec 11**

**After your attempt** [Evaluate Division walkthrough](https://www.youtube.com/watch?v=Uei1fwDoyKk)

**Practice.** Choose between union-find and traversal. Try weighted DFS for division and reverse DFS from the oceans.

- [ ] [Accounts Merge](https://neetcode.io/problems/accounts-merge/question?list=neetcode250)
- [ ] [Evaluate Division](https://neetcode.io/problems/evaluate-division/question?list=neetcode250)
- [ ] [Pacific Atlantic Water Flow](https://neetcode.io/problems/pacific-atlantic-water-flow/question?list=neetcode250)

**Sat Dec 12**

**After your attempt** [Open The Lock walkthrough](https://www.youtube.com/watch?v=Pzg3bCDY87w)

**Practice.** Use level BFS for unit-cost moves and leaf trimming for tree centers.

- [ ] [Open The Lock](https://neetcode.io/problems/open-the-lock/question?list=neetcode250)
- [ ] [Minimum Height Trees](https://neetcode.io/problems/minimum-height-trees/question?list=neetcode250)
- [ ] [Best Time to Buy And Sell Stock II](https://neetcode.io/problems/best-time-to-buy-and-sell-stock-ii/question?list=neetcode250)

**Sun Dec 13**

**After your attempt** [Alien Dictionary walkthrough](https://www.youtube.com/watch?v=6kTZYvNNyps)

**Practice.** Handle invalid prefixes and disconnected letters. Explain how you identify the sorted half.

- [ ] [Alien Dictionary](https://neetcode.io/problems/foreign-dictionary/question?list=neetcode250)
- [ ] [Search In Rotated Sorted Array](https://neetcode.io/problems/find-target-in-rotated-sorted-array/question?list=neetcode250)
- [ ] **Redo** [Find Minimum In Rotated Sorted Array](https://neetcode.io/problems/find-minimum-in-rotated-sorted-array/question?list=neetcode250)

**Mon Dec 14 · Flex or rest**

Finish carryover. Skip the extra work when you are on pace.

**Check before moving on.** Run Kahn’s algorithm from a blank editor on a chain, an isolated node, and a cycle. Give both an order and the cycle test. Also be able to explain what Jump Game’s farthest index means.

### Week 3 Binary search and linked structures

**Dec 15–Dec 21** · 16 new · pacing checkpoint 113/250

**Tue Dec 15**

**Review before** [Search Array](https://neetcode.io/courses/dsa-for-beginners/14) · 16 min

**Practice.** Trace duplicates and missing timestamps. For the hard, draw two partitions and check both crossing boundaries.

- [ ] [Search In Rotated Sorted Array II](https://neetcode.io/problems/search-in-rotated-sorted-array-ii/question?list=neetcode250)
- [ ] [Time Based Key Value Store](https://neetcode.io/problems/time-based-key-value-store/question?list=neetcode250)
- [ ] [Median of Two Sorted Arrays](https://neetcode.io/problems/median-of-two-sorted-arrays/question?list=neetcode250)

**Wed Dec 16**

**Review before** [Search Range](https://neetcode.io/courses/dsa-for-beginners/15) · 8 min

**Practice.** Write feasible(capacity), prove monotonicity, then reuse the first-true search.

- [ ] [Capacity to Ship Packages Within D Days](https://neetcode.io/problems/capacity-to-ship-packages-within-d-days/question?list=neetcode250)
- [ ] [Split Array Largest Sum](https://neetcode.io/problems/split-array-largest-sum/question?list=neetcode250)
- [ ] **Redo** [Koko Eating Bananas](https://neetcode.io/problems/eating-bananas/question?list=neetcode250)

**Thu Dec 17**

**Watch before** [Fast and Slow Pointers](https://neetcode.io/courses/advanced-algorithms/5) · 24 min

**Practice.** Use a fixed gap, Floyd’s cycle entry, and the split–reverse–merge pattern.

- [ ] [Remove Nth Node From End of List](https://neetcode.io/problems/remove-node-from-end-of-linked-list/question?list=neetcode250)
- [ ] [Find The Duplicate Number](https://neetcode.io/problems/find-duplicate-integer/question?list=neetcode250)
- [ ] [Reorder List](https://neetcode.io/problems/reorder-linked-list/question?list=neetcode250)

**Fri Dec 18**

**Review before** [Singly Linked Lists](https://neetcode.io/courses/dsa-for-beginners/5) · 12 min

**Practice.** Draw dummy heads and preserve the next pointer before rewiring.

- [ ] [Reverse Linked List II](https://neetcode.io/problems/reverse-linked-list-ii/question?list=neetcode250)
- [ ] [Add Two Numbers](https://neetcode.io/problems/add-two-numbers/question?list=neetcode250)
- [ ] **Redo** [Reverse Linked List](https://neetcode.io/problems/reverse-a-linked-list/question?list=neetcode250)

**Sat Dec 19**

**Review before** [Queues](https://neetcode.io/courses/dsa-for-beginners/7) · 4 min

**Practice.** Write the queue’s full and empty rules. Use a sentinel-based doubly linked list and map for LRU.

- [ ] [Design Circular Queue](https://neetcode.io/problems/design-circular-queue/question?list=neetcode250)
- [ ] [Copy List With Random Pointer](https://neetcode.io/problems/copy-linked-list-with-random-pointer/question?list=neetcode250)
- [ ] [LRU Cache](https://neetcode.io/problems/lru-cache/question?list=neetcode250)

**Sun Dec 20**

**After your attempt** [Find in Mountain Array walkthrough](https://www.youtube.com/watch?v=BGgYC-YkGvc)

**Practice.** Find the peak first. For Stock Span, identify what each stack entry summarizes.

- [ ] [Find in Mountain Array](https://neetcode.io/problems/find-in-mountain-array/question?list=neetcode250)
- [ ] [Rotate Array](https://neetcode.io/problems/rotate-array/question?list=neetcode250)
- [ ] [Online Stock Span](https://neetcode.io/problems/online-stock-span/question?list=neetcode250)

**Mon Dec 21 · Flex or rest**

Finish carryover. Skip the extra work when you are on pace.

**Check before moving on.** Write a first-true search and trace a failing candidate, then draw the pointers for reversing a list and removing its head.

### Week 4 Recursion trees and tries

**Dec 22–Dec 28** · 16 new · pacing checkpoint 129/250

**Tue Dec 22**

**Watch before** [Iterative DFS](https://neetcode.io/courses/advanced-algorithms/9) · 24 min

**Practice.** Trace call stack and explicit stack order on the same small tree.

- [ ] [Binary Tree Preorder Traversal](https://neetcode.io/problems/binary-tree-preorder-traversal/question?list=neetcode250)
- [ ] [Binary Tree Postorder Traversal](https://neetcode.io/problems/binary-tree-postorder-traversal/question?list=neetcode250)
- [ ] [Maximum Depth of Binary Tree](https://neetcode.io/problems/depth-of-binary-tree/question?list=neetcode250)

**Wed Dec 23**

**Review before** [Factorial](https://neetcode.io/courses/dsa-for-beginners/8) · 11 min

**Practice.** State the null base case and what each call returns to its parent.

- [ ] [Diameter of Binary Tree](https://neetcode.io/problems/binary-tree-diameter/question?list=neetcode250)
- [ ] [Same Tree](https://neetcode.io/problems/same-binary-tree/question?list=neetcode250)
- [ ] [Subtree of Another Tree](https://neetcode.io/problems/subtree-of-a-binary-tree/question?list=neetcode250)

**Thu Dec 24**

**After your attempt** [Validate Binary Search Tree walkthrough](https://www.youtube.com/watch?v=s6ATEkipzow)

**Practice.** Pass path state or ancestor bounds down the tree, then use BST ordering.

- [ ] [Count Good Nodes In Binary Tree](https://neetcode.io/problems/count-good-nodes-in-binary-tree/question?list=neetcode250)
- [ ] [Validate Binary Search Tree](https://neetcode.io/problems/valid-binary-search-tree/question?list=neetcode250)
- [ ] [Lowest Common Ancestor of a Binary Search Tree](https://neetcode.io/problems/lowest-common-ancestor-in-binary-search-tree/question?list=neetcode250)

**Fri Dec 25**

**After your attempt** [Delete Node in a BST walkthrough](https://www.youtube.com/watch?v=LFzAoJJt92M)

**Practice.** Trace deleting a node with two children and explain why BST inorder is sorted.

- [ ] [Insert into a Binary Search Tree](https://neetcode.io/problems/insert-into-a-binary-search-tree/question?list=neetcode250)
- [ ] [Delete Node in a BST](https://neetcode.io/problems/delete-node-in-a-bst/question?list=neetcode250)
- [ ] **Redo** [Kth Smallest Element In a Bst](https://neetcode.io/problems/kth-smallest-integer-in-bst/question?list=neetcode250)

**Sat Dec 26**

**After your attempt** [Binary Tree Maximum Path Sum walkthrough](https://www.youtube.com/watch?v=Hr5cWUld4vU)

**Practice.** Distinguish work before and after recursion. For path sum, separate the contribution returned upward from the best complete path.

- [ ] [Delete Leaves With a Given Value](https://neetcode.io/problems/delete-leaves-with-a-given-value/question?list=neetcode250)
- [ ] [Decode String](https://neetcode.io/problems/decode-string/question?list=neetcode250)
- [ ] [Binary Tree Maximum Path Sum](https://neetcode.io/problems/binary-tree-maximum-path-sum/question?list=neetcode250)

**Sun Dec 27**

**Watch before** [Trie](https://neetcode.io/courses/advanced-algorithms/6) · 16 min

**Practice.** Distinguish prefix from terminal word. For serialization, preserve null structure and test a round trip.

- [ ] [Implement Trie Prefix Tree](https://neetcode.io/problems/implement-prefix-tree/question?list=neetcode250)
- [ ] [Serialize And Deserialize Binary Tree](https://neetcode.io/problems/serialize-and-deserialize-binary-tree/question?list=neetcode250)
- [ ] **Redo** [Balanced Binary Tree](https://neetcode.io/problems/balanced-binary-tree/question?list=neetcode250)

**Mon Dec 28 · Flex or rest**

Finish carryover. Skip the extra work when you are on pace.

**Check before moving on.** On one tree, trace preorder, postorder, and level order. State what a diameter call returns and show how ancestor bounds catch a deeper BST violation.

### Week 5 Heaps and backtracking

**Dec 29–Jan 4** · 16 new · pacing checkpoint 145/250

**Tue Dec 29**

**After your attempt** [Task Scheduler walkthrough](https://www.youtube.com/watch?v=s8p8ukTyA2I)

**Practice.** Track when a task or character can return. For IPO, separate eligible projects from those you still cannot afford.

- [ ] [Task Scheduler](https://neetcode.io/problems/task-scheduling/question?list=neetcode250)
- [ ] [Reorganize String](https://neetcode.io/problems/reorganize-string/question?list=neetcode250)
- [ ] [IPO](https://neetcode.io/problems/ipo/question?list=neetcode250)

**Wed Dec 30**

**After your attempt** [Single Threaded CPU walkthrough](https://www.youtube.com/watch?v=RR1n-d4oYqE)

**Practice.** Contrast the “next task” heap with pickup and drop-off events. Build a max-heap and shrink its active range for the redo.

- [ ] [Single Threaded CPU](https://neetcode.io/problems/single-threaded-cpu/question?list=neetcode250)
- [ ] [Car Pooling](https://neetcode.io/problems/car-pooling/question?list=neetcode250)
- [ ] **Redo** [Sort an Array](https://neetcode.io/problems/sort-an-array/question?list=neetcode250) · in-place heapsort

**Thu Dec 31**

**Watch before** [Two Heaps](https://neetcode.io/courses/advanced-algorithms/10) · 22 min

**Practice.** Trace the two-heap ordering and size rules. For the redo, keep a size-k heap.

- [ ] [Find Median From Data Stream](https://neetcode.io/problems/find-median-in-a-data-stream/question?list=neetcode250)
- [ ] [Majority Element II](https://neetcode.io/problems/majority-element-ii/question?list=neetcode250)
- [ ] **Redo** [Kth Largest Element In An Array](https://neetcode.io/problems/kth-largest-element-in-an-array/question?list=neetcode250)

**Fri Jan 1**

**Watch before** [Subsets](https://neetcode.io/courses/advanced-algorithms/11) · 22 min

**Practice.** Explain the choice tree and why skipping equal siblings still permits duplicate values deeper in a branch.

- [ ] [Sum of All Subsets XOR Total](https://neetcode.io/problems/sum-of-all-subset-xor-totals/question?list=neetcode250)
- [ ] [Subsets II](https://neetcode.io/problems/subsets-ii/question?list=neetcode250)
- [ ] [Generate Parentheses](https://neetcode.io/problems/generate-parentheses/question?list=neetcode250)

**Sat Jan 2**

**Watch before** [Combinations](https://neetcode.io/courses/advanced-algorithms/12) · 17 min

**Practice.** Make start index, remaining choices, and the stopping rule explicit.

- [ ] [Combinations](https://neetcode.io/problems/combinations/question?list=neetcode250)
- [ ] [Combination Sum II](https://neetcode.io/problems/combination-target-sum-ii/question?list=neetcode250)
- [ ] [Letter Combinations of a Phone Number](https://neetcode.io/problems/combinations-of-a-phone-number/question?list=neetcode250)

**Sun Jan 3**

**Watch before** [Permutations](https://neetcode.io/courses/advanced-algorithms/13) · 18 min

**Practice.** Track used positions or counts, then add the column and diagonal constraints for Queens.

- [ ] [Permutations](https://neetcode.io/problems/permutations/question?list=neetcode250)
- [ ] [Permutations II](https://neetcode.io/problems/permutations-ii/question?list=neetcode250)
- [ ] [N Queens](https://neetcode.io/problems/n-queens/question?list=neetcode250)

**Mon Jan 4 · Flex or rest**

Finish carryover. Skip the extra work when you are on pace.

**Check before moving on.** Sketch the active heap and sorted suffix in heapsort. Then explain the two-heap median invariant and skip duplicate siblings in Subsets II.

### Week 6 Weighted graphs and search

**Jan 5–Jan 11** · 16 new · pacing checkpoint 161/250

**Tue Jan 5**

**Watch before** [Dijkstra’s](https://neetcode.io/courses/advanced-algorithms/14) · 23 min

**Practice.** Start with ordinary Dijkstra, then change the path metric. For flights, track stops with a bounded relaxation.

- [ ] [Network Delay Time](https://neetcode.io/problems/network-delay-time/question?list=neetcode250)
- [ ] [Path with Minimum Effort](https://neetcode.io/problems/path-with-minimum-effort/question?list=neetcode250)
- [ ] [Cheapest Flights Within K Stops](https://neetcode.io/problems/cheapest-flight-path/question?list=neetcode250)

**Wed Jan 6**

**Watch before** [Prim’s](https://neetcode.io/courses/advanced-algorithms/15) · 24 min

**Practice.** Compare an MST frontier with the minimum-required-height path on a grid.

- [ ] [Min Cost to Connect All Points](https://neetcode.io/problems/min-cost-to-connect-points/question?list=neetcode250)
- [ ] [Swim In Rising Water](https://neetcode.io/problems/swim-in-rising-water/question?list=neetcode250)
- [ ] **Redo** [Last Stone Weight](https://neetcode.io/problems/last-stone-weight/question?list=neetcode250)

**Thu Jan 7**

**Watch before** [Kruskal’s](https://neetcode.io/courses/advanced-algorithms/16) · 11 min

**Practice.** Rebuild an MST while forcing or excluding an edge. Use small greedy problems alongside it.

- [ ] [Find Critical and Pseudo Critical Edges in Minimum Spanning Tree](https://neetcode.io/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/question?list=neetcode250)
- [ ] [Merge Triplets to Form Target Triplet](https://neetcode.io/problems/merge-triplets-to-form-target/question?list=neetcode250)
- [ ] [Lemonade Change](https://neetcode.io/problems/lemonade-change/question?list=neetcode250)

**Fri Jan 8**

**After your attempt** [Word Search walkthrough](https://www.youtube.com/watch?v=pfiQ_PS1g8E)

**Practice.** Restore the grid after backtracking, branch on trie wildcards, and reuse BFS layers for word transformations.

- [ ] [Word Search](https://neetcode.io/problems/search-for-word/question?list=neetcode250)
- [ ] [Design Add And Search Words Data Structure](https://neetcode.io/problems/design-word-search-data-structure/question?list=neetcode250)
- [ ] [Word Ladder](https://neetcode.io/problems/word-ladder/question?list=neetcode250)

**Sat Jan 9**

**After your attempt** [Build a Matrix With Conditions walkthrough](https://www.youtube.com/watch?v=khTKB1PzCuw)

**Practice.** Run topological sort independently for rows and columns. Test a cycle and an isolated node.

- [ ] [Build a Matrix With Conditions](https://neetcode.io/problems/build-a-matrix-with-conditions/question?list=neetcode250)
- [ ] [Hand of Straights](https://neetcode.io/problems/hand-of-straights/question?list=neetcode250)
- [ ] **Redo** [Course Schedule II](https://neetcode.io/problems/course-schedule-ii/question?list=neetcode250)

**Sun Jan 10**

**After your attempt** [Word Search II walkthrough](https://www.youtube.com/watch?v=asbcE9mZz_U)

**Practice.** Prune trie branches and symmetric search states. Give the pairing argument for Boats.

- [ ] [Word Search II](https://neetcode.io/problems/search-for-word-ii/question?list=neetcode250)
- [ ] [Matchsticks to Square](https://neetcode.io/problems/matchsticks-to-square/question?list=neetcode250)
- [ ] [Boats to Save People](https://neetcode.io/problems/boats-to-save-people/question?list=neetcode250)

**Mon Jan 11 · Flex or rest**

Finish carryover. Skip the extra work when you are on pace.

**Check before moving on.** Explain when you would use BFS, Dijkstra, Prim, or Kruskal on four small inputs. Before DP, trace recursive take-or-skip and circle a repeated subproblem.

### Week 7 One dimensional dynamic programming

**Jan 12–Jan 18** · 16 new · pacing checkpoint 177/250

**Tue Jan 12**

**Watch before** [1-Dimension DP](https://neetcode.io/courses/dsa-for-beginners/32) · 20 min

**Practice.** Start from a recurrence and base cases. Convert one solution from memoization to tabulation.

- [ ] [Climbing Stairs](https://neetcode.io/problems/climbing-stairs/question?list=neetcode250)
- [ ] [Min Cost Climbing Stairs](https://neetcode.io/problems/min-cost-climbing-stairs/question?list=neetcode250)
- [ ] [N-th Tribonacci Number](https://neetcode.io/problems/n-th-tribonacci-number/question?list=neetcode250)

**Wed Jan 13**

**After your attempt** [House Robber walkthrough](https://www.youtube.com/watch?v=73r3KWiEvyk)

**Practice.** Reuse take-or-skip on a line, a circle, and a tree. Explain the two quantities returned by each tree node.

- [ ] [House Robber](https://neetcode.io/problems/house-robber/question?list=neetcode250)
- [ ] [House Robber II](https://neetcode.io/problems/house-robber-ii/question?list=neetcode250)
- [ ] [House Robber III](https://neetcode.io/problems/house-robber-iii/question?list=neetcode250)

**Thu Jan 14**

**After your attempt** [Coin Change walkthrough](https://www.youtube.com/watch?v=H9bfqozjoqs)

**Practice.** Define the state by amount and explain why reuse is allowed.

- [ ] [Coin Change](https://neetcode.io/problems/coin-change/question?list=neetcode250)
- [ ] [Perfect Squares](https://neetcode.io/problems/perfect-squares/question?list=neetcode250)
- [ ] **Redo** [Climbing Stairs](https://neetcode.io/problems/climbing-stairs/question?list=neetcode250)

**Fri Jan 15**

**After your attempt** [Word Break walkthrough](https://www.youtube.com/watch?v=Sx9NNgInc3A)

**Practice.** Use a suffix index and handle empty suffixes. For Word Break II, return the valid completions for each suffix.

- [ ] [Decode Ways](https://neetcode.io/problems/decode-ways/question?list=neetcode250)
- [ ] [Word Break](https://neetcode.io/problems/word-break/question?list=neetcode250)
- [ ] [Word Break II](https://neetcode.io/problems/word-break-ii/question?list=neetcode250)

**Sat Jan 16**

**After your attempt** [Longest Increasing Subsequence walkthrough](https://www.youtube.com/watch?v=cjWnW0hdF1Y)

**Practice.** State whether the answer ends at the current index. Keep both extrema for products.

- [ ] [Longest Increasing Subsequence](https://neetcode.io/problems/longest-increasing-subsequence/question?list=neetcode250)
- [ ] [Maximum Product Subarray](https://neetcode.io/problems/maximum-product-subarray/question?list=neetcode250)
- [ ] [Integer Break](https://neetcode.io/problems/integer-break/question?list=neetcode250)

**Sun Jan 17**

**After your attempt** [Stone Game III walkthrough](https://www.youtube.com/watch?v=HsLG5QW9CFQ)

**Practice.** Explain why order matters for counting and what a score difference represents. Do the 1-D DP check after this session.

- [ ] [Combination Sum IV](https://neetcode.io/problems/combination-sum-iv/question?list=neetcode250)
- [ ] [Stone Game III](https://neetcode.io/problems/stone-game-iii/question?list=neetcode250)
- [ ] **Redo** [House Robber](https://neetcode.io/problems/house-robber/question?list=neetcode250)

**Mon Jan 18 · Flex or rest**

Finish carryover. Skip the extra work when you are on pace.

**Check before moving on.** From a blank editor, derive and code House Robber with memoization and tabulation. State the base cases and explain why Coin Change may reuse a coin. If you still need a hint, use Monday to retry. If needed, move an independent matrix, bit, or greedy assignment forward while you rebuild the 1-D recurrence before starting 2-D DP.

### Week 8 Two dimensional dynamic programming

**Jan 19–Jan 25** · 16 new · pacing checkpoint 193/250

**Tue Jan 19**

**Watch before** [2-Dimension DP](https://neetcode.io/courses/dsa-for-beginners/33) · 22 min

**Practice.** Change the state to row and column. Keep the same dependency logic across counting and minimum cost.

- [ ] [Unique Paths](https://neetcode.io/problems/count-paths/question?list=neetcode250)
- [ ] [Unique Paths II](https://neetcode.io/problems/unique-paths-ii/question?list=neetcode250)
- [ ] [Minimum Path Sum](https://neetcode.io/problems/minimum-path-sum/question?list=neetcode250)

**Wed Jan 20**

**Watch before** [Palindromes](https://neetcode.io/courses/advanced-algorithms/21) · 17 min

**Practice.** Handle even and odd palindrome centers. Use memoized DFS on increasing edges for the matrix problem.

- [ ] [Longest Palindromic Substring](https://neetcode.io/problems/longest-palindromic-substring/question?list=neetcode250)
- [ ] [Palindromic Substrings](https://neetcode.io/problems/palindromic-substrings/question?list=neetcode250)
- [ ] [Longest Increasing Path In a Matrix](https://neetcode.io/problems/longest-increasing-path-in-matrix/question?list=neetcode250)

**Thu Jan 21**

**Watch before** [LCS](https://neetcode.io/courses/advanced-algorithms/20) · 32 min

**Practice.** Use two string positions and derive which smaller states you depend on.

- [ ] [Longest Common Subsequence](https://neetcode.io/problems/longest-common-subsequence/question?list=neetcode250)
- [ ] [Interleaving String](https://neetcode.io/problems/interleaving-string/question?list=neetcode250)
- [ ] **Redo** [Word Break](https://neetcode.io/problems/word-break/question?list=neetcode250)

**Fri Jan 22**

**Watch before** [0/1 Knapsack](https://neetcode.io/courses/advanced-algorithms/18) · 28 min

**Practice.** Start with item index and remaining sum. Explain why a compressed 0/1 table runs backward.

- [ ] [Partition Equal Subset Sum](https://neetcode.io/problems/partition-equal-subset-sum/question?list=neetcode250)
- [ ] [Last Stone Weight II](https://neetcode.io/problems/last-stone-weight-ii/question?list=neetcode250)
- [ ] [Target Sum](https://neetcode.io/problems/target-sum/question?list=neetcode250)

**Sat Jan 23**

**Watch before** [Unbounded Knapsack](https://neetcode.io/courses/advanced-algorithms/19) · 30 min

**Practice.** Compare unlimited coin use with 0/1 choices. For pattern matching, trace both branches of a starred token.

- [ ] [Coin Change II](https://neetcode.io/problems/coin-change-ii/question?list=neetcode250)
- [ ] [Best Time to Buy And Sell Stock With Cooldown](https://neetcode.io/problems/buy-and-sell-crypto-with-cooldown/question?list=neetcode250)
- [ ] [Regular Expression Matching](https://neetcode.io/problems/regular-expression-matching/question?list=neetcode250)

**Sun Jan 24**

**After your attempt** [Edit Distance walkthrough](https://www.youtube.com/watch?v=XYi2-LPrwm4)

**Practice.** Write what empty prefixes contribute and trace a tiny table by hand.

- [ ] [Edit Distance](https://neetcode.io/problems/edit-distance/question?list=neetcode250)
- [ ] [Distinct Subsequences](https://neetcode.io/problems/count-subsequences/question?list=neetcode250)
- [ ] **Redo** [Longest Common Subsequence](https://neetcode.io/problems/longest-common-subsequence/question?list=neetcode250)

**Mon Jan 25 · Flex or rest**

Finish carryover. Skip the extra work when you are on pace.

**Check before moving on.** Fill a 3×3 Unique Paths table and a small LCS table by hand. Explain which dependencies drive each fill order and why compressed 0/1 and unbounded knapsack loop in opposite directions.

### Week 9 Greedy and intervals

**Jan 26–Feb 1** · 16 new · pacing checkpoint 209/250

**Tue Jan 26**

**After your attempt** [Jump Game II walkthrough](https://www.youtube.com/watch?v=dJ7sWiOoK7g)

**Practice.** Compare reachable ranges with sliding-window reachability. For Candy, satisfy neighbor constraints from both directions.

- [ ] [Jump Game II](https://neetcode.io/problems/jump-game-ii/question?list=neetcode250)
- [ ] [Jump Game VII](https://neetcode.io/problems/jump-game-vii/question?list=neetcode250)
- [ ] [Candy](https://neetcode.io/problems/candy/question?list=neetcode250)

**Wed Jan 27**

**After your attempt** [Valid Parenthesis String walkthrough](https://www.youtube.com/watch?v=QhPdNS143Qg)

**Practice.** Write the invariant and test a case where an early greedy choice could fail.

- [ ] [Partition Labels](https://neetcode.io/problems/partition-labels/question?list=neetcode250)
- [ ] [Valid Parenthesis String](https://neetcode.io/problems/valid-parenthesis-string/question?list=neetcode250)
- [ ] **Redo** [Jump Game](https://neetcode.io/problems/jump-game/question?list=neetcode250)

**Thu Jan 28**

**After your attempt** [Merge Intervals walkthrough](https://www.youtube.com/watch?v=44H3cEC2fFM)

**Practice.** Sort by start time and make the overlap boundary explicit.

- [ ] [Meeting Rooms](https://neetcode.io/problems/meeting-schedule/question?list=neetcode250)
- [ ] [Merge Intervals](https://neetcode.io/problems/merge-intervals/question?list=neetcode250)
- [ ] [Insert Interval](https://neetcode.io/problems/insert-new-interval/question?list=neetcode250)

**Fri Jan 29**

**After your attempt** [Meeting Rooms II walkthrough](https://www.youtube.com/watch?v=FdzJmTCVyJU)

**Practice.** Compare sorting by finish time with keeping active endings in a heap.

- [ ] [Non Overlapping Intervals](https://neetcode.io/problems/non-overlapping-intervals/question?list=neetcode250)
- [ ] [Meeting Rooms II](https://neetcode.io/problems/meeting-schedule-ii/question?list=neetcode250)
- [ ] [Excel Sheet Column Title](https://neetcode.io/problems/excel-sheet-column-title/question?list=neetcode250)

**Sat Jan 30**

**After your attempt** [Meeting Rooms III walkthrough](https://www.youtube.com/watch?v=2VLwjvODQbA)

**Practice.** Track free room IDs and next release times with separate priority queues.

- [ ] [Meeting Rooms III](https://neetcode.io/problems/meeting-rooms-iii/question?list=neetcode250)
- [ ] [Stone Game](https://neetcode.io/problems/stone-game/question?list=neetcode250)
- [ ] **Redo** [Single Threaded CPU](https://neetcode.io/problems/single-threaded-cpu/question?list=neetcode250)

**Sun Jan 31**

**After your attempt** [Minimum Interval to Include Each Query walkthrough](https://www.youtube.com/watch?v=5hQ5WWW5awQ)

**Practice.** Sort queries and expire intervals from the candidate heap. Review Euclid’s algorithm before GCD traversal.

- [ ] [Minimum Interval to Include Each Query](https://neetcode.io/problems/minimum-interval-including-query/question?list=neetcode250)
- [ ] [Stone Game II](https://neetcode.io/problems/stone-game-ii/question?list=neetcode250)
- [ ] [Greatest Common Divisor of Strings](https://neetcode.io/problems/greatest-common-divisor-of-strings/question?list=neetcode250)

**Mon Feb 1 · Flex or rest**

Finish carryover. Skip the extra work when you are on pace.

**Check before moving on.** Give the safe greedy choice for Non-overlapping Intervals, distinguish that from merging overlaps, and explain why the Meeting Rooms II heap holds active end times.

### Week 10 Bits math and union find

**Feb 2–Feb 8** · 16 new · pacing checkpoint 225/250

**Tue Feb 2**

**Watch before** [Bit Operations](https://neetcode.io/courses/dsa-for-beginners/34) · 17 min

**Practice.** Explain what clearing the lowest set bit does and why equal values cancel under XOR.

- [ ] [Number of 1 Bits](https://neetcode.io/problems/number-of-one-bits/question?list=neetcode250)
- [ ] [Counting Bits](https://neetcode.io/problems/counting-bits/question?list=neetcode250)
- [ ] [Missing Number](https://neetcode.io/problems/missing-number/question?list=neetcode250)

**Wed Feb 3**

**After your attempt** [Sum of Two Integers walkthrough](https://www.youtube.com/watch?v=gVUrDV4tZfY)

**Practice.** Trace carry bits with a fixed-width mask. In the array problem, use indices as implicit buckets and handle duplicate values.

- [ ] [Reverse Bits](https://neetcode.io/problems/reverse-bits/question?list=neetcode250)
- [ ] [Sum of Two Integers](https://neetcode.io/problems/sum-of-two-integers/question?list=neetcode250)
- [ ] [First Missing Positive](https://neetcode.io/problems/first-missing-positive/question?list=neetcode250)

**Thu Feb 4**

**After your attempt** [Bitwise AND of Numbers Range walkthrough](https://www.youtube.com/watch?v=R3T0olAhUq0)

**Practice.** Track overflow bounds and find a common bit prefix.

- [ ] [Reverse Integer](https://neetcode.io/problems/reverse-integer/question?list=neetcode250)
- [ ] [Bitwise AND of Numbers Range](https://neetcode.io/problems/bitwise-and-of-numbers-range/question?list=neetcode250)
- [ ] **Redo** [Single Number](https://neetcode.io/problems/single-number/question?list=neetcode250)

**Fri Feb 5**

**After your attempt** [Minimum Array End walkthrough](https://www.youtube.com/watch?v=4pP-0UpEok4)

**Practice.** Place bits in available positions, then practice decimal carry. For flights, use every ticket and build the itinerary in reverse postorder.

- [ ] [Minimum Array End](https://neetcode.io/problems/minimum-array-end/question?list=neetcode250)
- [ ] [Multiply Strings](https://neetcode.io/problems/multiply-strings/question?list=neetcode250)
- [ ] [Reconstruct Itinerary](https://neetcode.io/problems/reconstruct-flight-path/question?list=neetcode250)

**Sat Feb 6**

**After your attempt** [Pow(x, n) walkthrough](https://www.youtube.com/watch?v=g9YQyYi4IQQ)

**Practice.** Reuse Euclid and exponentiation by squaring, then redo the Queens constraints to count solutions.

- [ ] [Insert Greatest Common Divisors in Linked List](https://neetcode.io/problems/insert-greatest-common-divisors-in-linked-list/question?list=neetcode250)
- [ ] [Pow(x, n)](https://neetcode.io/problems/pow-x-n/question?list=neetcode250)
- [ ] [N Queens II](https://neetcode.io/problems/n-queens-ii/question?list=neetcode250)

**Sun Feb 7**

**After your attempt** [Greatest Common Divisor Traversal walkthrough](https://www.youtube.com/watch?v=jZ-RVp5CVYY)

**Practice.** Factor numbers and union through common primes. Explain the special case for 1.

- [ ] [Greatest Common Divisor Traversal](https://neetcode.io/problems/greatest-common-divisor-traversal/question?list=neetcode250)
- [ ] [Roman to Integer](https://neetcode.io/problems/roman-to-integer/question?list=neetcode250)
- [ ] **Redo** [Redundant Connection](https://neetcode.io/problems/redundant-connection/question?list=neetcode250)

**Mon Feb 8 · Flex or rest**

Finish carryover. Skip the extra work when you are on pace.

**Check before moving on.** Trace XOR cancellation, one carry step, and Euclid’s algorithm. Explain what each union-find group represents in GCD Traversal.

### Week 11 Mixed practice and Segment Tree

**Feb 9–Feb 15** · 16 new · pacing checkpoint 241/250

**Tue Feb 9**

**Watch before** [Segment Tree](https://neetcode.io/courses/advanced-algorithms/8) · 27 min

**Practice.** For the lesson, trace a point update and a range query on four elements. Then practice matrix indexing and layer boundaries.

- [ ] [Transpose Matrix](https://neetcode.io/problems/transpose-matrix/question?list=neetcode250)
- [ ] [Rotate Image](https://neetcode.io/problems/rotate-matrix/question?list=neetcode250)
- [ ] [Spiral Matrix](https://neetcode.io/problems/spiral-matrix/question?list=neetcode250)

**Wed Feb 10**

**After your attempt** [LFU Cache walkthrough](https://www.youtube.com/watch?v=bLEIHn-DgoA)

**Practice.** Rebuild the LRU list first, then add frequency buckets and track the minimum frequency.

- [ ] [Simplify Path](https://neetcode.io/problems/simplify-path/question?list=neetcode250)
- [ ] [LFU Cache](https://neetcode.io/problems/lfu-cache/question?list=neetcode250)
- [ ] **Redo** [LRU Cache](https://neetcode.io/problems/lru-cache/question?list=neetcode250)

**Thu Feb 11**

**After your attempt** [Merge K Sorted Lists walkthrough](https://www.youtube.com/watch?v=q5a5OiGbT6Q)

**Practice.** Merge sorted streams by keeping one current candidate from each source.

- [ ] [Merge K Sorted Lists](https://neetcode.io/problems/merge-k-sorted-linked-lists/question?list=neetcode250)
- [ ] [Design Twitter](https://neetcode.io/problems/design-twitter-feed/question?list=neetcode250)
- [ ] [Plus One](https://neetcode.io/problems/plus-one/question?list=neetcode250)

**Fri Feb 12**

**After your attempt** [Reverse Nodes In K Group walkthrough](https://www.youtube.com/watch?v=1UOPsfP85V4)

**Practice.** Confirm that a full group exists, then reconnect both boundaries after reversal.

- [ ] [Reverse Nodes In K Group](https://neetcode.io/problems/reverse-nodes-in-k-group/question?list=neetcode250)
- [ ] [Add Binary](https://neetcode.io/problems/add-binary/question?list=neetcode250)
- [ ] **Redo** [Reverse Linked List II](https://neetcode.io/problems/reverse-linked-list-ii/question?list=neetcode250)

**Sat Feb 13**

**After your attempt** [Partition to K Equal Sum Subsets walkthrough](https://www.youtube.com/watch?v=mBk4I0X46oI)

**Practice.** Explain what gets restored after a choice and which symmetric branches can be skipped.

- [ ] [Palindrome Partitioning](https://neetcode.io/problems/palindrome-partitioning/question?list=neetcode250)
- [ ] [Partition to K Equal Sum Subsets](https://neetcode.io/problems/partition-to-k-equal-sum-subsets/question?list=neetcode250)
- [ ] [Longest Happy String](https://neetcode.io/problems/longest-happy-string/question?list=neetcode250)

**Sun Feb 14**

**After your attempt** [Gas Station walkthrough](https://www.youtube.com/watch?v=lJwbPZGo05A)

**Practice.** Explain the reset point, queue order, and alternating-run invariant.

- [ ] [Gas Station](https://neetcode.io/problems/gas-station/question?list=neetcode250)
- [ ] [Dota2 Senate](https://neetcode.io/problems/dota2-senate/question?list=neetcode250)
- [ ] [Longest Turbulent Subarray](https://neetcode.io/problems/longest-turbulent-subarray/question?list=neetcode250)

**Mon Feb 15 · Flex or rest**

Finish carryover. Skip the extra work when you are on pace.

**Check before moving on.** Solve one linked-list redo from blank and explain one backtracking pruning rule. Do a two-minute complexity check on your least confident problem.

### Week 12 Final new problems and mixed recall

**Feb 16–Feb 22** · 9 new · pacing checkpoint 250/250

**Tue Feb 16**

**After your attempt** [Find K Closest Elements walkthrough](https://www.youtube.com/watch?v=o-YDQzHoaKM)

**Practice.** Sort and skip duplicates for 4Sum. Use a boundary search for the start of the closest window.

- [ ] [4Sum](https://neetcode.io/problems/4sum/question?list=neetcode250)
- [ ] [Find K Closest Elements](https://neetcode.io/problems/find-k-closest-elements/question?list=neetcode250)
- [ ] **Redo** [Capacity to Ship Packages Within D Days](https://neetcode.io/problems/capacity-to-ship-packages-within-d-days/question?list=neetcode250)

**Wed Feb 17**

**After your attempt** [Maximum Frequency Stack walkthrough](https://www.youtube.com/watch?v=Z6idIicFDOE)

**Practice.** Compare Floyd’s cycle detection with a visited set. For the stack, break equal frequencies by recency.

- [ ] [Happy Number](https://neetcode.io/problems/non-cyclical-number/question?list=neetcode250)
- [ ] [Maximum Frequency Stack](https://neetcode.io/problems/maximum-frequency-stack/question?list=neetcode250)

**Thu Feb 18**

**After your attempt** [Construct Quad Tree walkthrough](https://www.youtube.com/watch?v=UQ-1sBMV0v4)

**Practice.** Work with row and column bounds, then separate reading original zeros from writing markers.

- [ ] [Construct Quad Tree](https://neetcode.io/problems/construct-quad-tree/question?list=neetcode250)
- [ ] [Set Matrix Zeroes](https://neetcode.io/problems/set-zeroes-in-matrix/question?list=neetcode250)

**Fri Feb 19**

**After your attempt** [Extra Characters in a String walkthrough](https://www.youtube.com/watch?v=ONstwO1cD7c)

**Practice.** Solve suffix DP over candidate prefixes. In the redo, explain why duplicate siblings are skipped.

- [ ] [Extra Characters in a String](https://neetcode.io/problems/extra-characters-in-a-string/question?list=neetcode250)
- [ ] **Redo** [Combination Sum II](https://neetcode.io/problems/combination-target-sum-ii/question?list=neetcode250)

**Sat Feb 20**

**After your attempt** [Burst Balloons walkthrough](https://www.youtube.com/watch?v=VFskby7lUbw)

**Practice.** Decide which balloon is last, then explain the surviving boundaries of each interval state.

- [ ] [Burst Balloons](https://neetcode.io/problems/burst-balloons/question?list=neetcode250)
- [ ] **Redo** [Minimum Path Sum](https://neetcode.io/problems/minimum-path-sum/question?list=neetcode250)

**Sun Feb 21**

**After your attempt** [Detect Squares walkthrough](https://www.youtube.com/watch?v=bahebearrDc)

**Practice.** Count multiplicities and complete a square from a diagonal candidate. Repeat the greedy reset argument from memory.

- [ ] [Detect Squares](https://neetcode.io/problems/count-squares/question?list=neetcode250)
- [ ] **Redo** [Gas Station](https://neetcode.io/problems/gas-station/question?list=neetcode250)

**Mon Feb 22 · Flex or rest**

Finish carryover. Skip the extra work when you are on pace.

**Check before moving on.** Check 250 against your dashboard and move any incomplete or hinted problems to the February 23–28 slots. Pick your weakest two patterns for cold attempts.

### Week 13 Catch up and final cold attempts

**Feb 23–Feb 28** · 0 new · finish carryover before the review picks

**Tue Feb 23**

**After your attempt** [Sort Colors walkthrough](https://www.youtube.com/watch?v=4xbWSRZHqac)

**Practice.** Finish missed solves first. Test triples with duplicates and a swapped-in unknown element.

- [ ] **Redo** [Sort Colors](https://neetcode.io/problems/sort-colors/question?list=neetcode250) · counting then Dutch National Flag
- [ ] **Redo** [Sort an Array](https://neetcode.io/problems/sort-an-array/question?list=neetcode250) · in-place heapsort

**Wed Feb 24**

**After your attempt** [Koko Eating Bananas walkthrough](https://www.youtube.com/watch?v=U2SozAs9RzA)

**Practice.** Finish missed solves first. State the search interval and why it shrinks.

- [ ] **Redo** [Koko Eating Bananas](https://neetcode.io/problems/eating-bananas/question?list=neetcode250)
- [ ] **Redo** [Search In Rotated Sorted Array](https://neetcode.io/problems/find-target-in-rotated-sorted-array/question?list=neetcode250)

**Thu Feb 25**

**After your attempt** [Reorder List walkthrough](https://www.youtube.com/watch?v=S5bfdUTrKLM)

**Practice.** Finish missed solves first. State ancestor bounds and draw the split–reverse–merge.

- [ ] **Redo** [Validate Binary Search Tree](https://neetcode.io/problems/valid-binary-search-tree/question?list=neetcode250)
- [ ] **Redo** [Reorder List](https://neetcode.io/problems/reorder-linked-list/question?list=neetcode250)

**Fri Feb 26**

**After your attempt** [Subsets II walkthrough](https://www.youtube.com/watch?v=Vn2v6ajA7U0)

**Practice.** Finish missed solves first. Explain skipped branches and why the top-k heap root is the cutoff.

- [ ] **Redo** [Subsets II](https://neetcode.io/problems/subsets-ii/question?list=neetcode250)
- [ ] **Redo** [Kth Largest Element In An Array](https://neetcode.io/problems/kth-largest-element-in-an-array/question?list=neetcode250)

**Sat Feb 27**

**After your attempt** [Course Schedule II walkthrough](https://www.youtube.com/watch?v=Akt3glAwyfY)

**Practice.** Finish missed solves first. Explain the reachable range and check for a cycle.

- [ ] **Redo** [Jump Game II](https://neetcode.io/problems/jump-game-ii/question?list=neetcode250)
- [ ] **Redo** [Course Schedule II](https://neetcode.io/problems/course-schedule-ii/question?list=neetcode250)

**Sun Feb 28**

**After your attempt** [Longest Common Subsequence walkthrough](https://www.youtube.com/watch?v=Ua0GhsJSlWM)

**Practice.** Reconcile the 250 checklist and both course counters. Derive each recurrence and trace the base cases.

- [ ] **Redo** [House Robber](https://neetcode.io/problems/house-robber/question?list=neetcode250)
- [ ] **Redo** [Longest Common Subsequence](https://neetcode.io/problems/longest-common-subsequence/question?list=neetcode250)

**Check before moving on.** By February 28, check the authenticated dashboard for 250/250 and the course progress for 35/35 and 22/22. Keep any remaining hinted solves in your redo rotation.

## Finish both courses

The schedule includes the remaining **eight beginner lessons** and **17 Advanced Algorithms lessons** shown in your screenshots, including Hash Implementation and Segment Tree. Lessons marked **Review before** are refreshers. [Beginner course](https://neetcode.io/courses/dsa-for-beginners/0) · [Advanced Algorithms](https://neetcode.io/courses/advanced-algorithms/0)
