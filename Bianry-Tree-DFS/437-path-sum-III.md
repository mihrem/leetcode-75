# 437. Path Sum III
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used recursive Depth-First Search (DFS) to count paths that equal `targetSum`.
- `count_from()` checks paths starting from the current node.
- Return 0 if the node is empty.
- Subtract `node.val` from `remaining`.
- If `remaining == 0`, count the current path.
- Continue checking both children because more valid paths may exist.
- `dfs()` visits every node and calls `count_from()` to count paths starting there.
- Add the counts from both subtrees and return the total.

## Example
For `root = [10, 5, -3, 3, 2, null, 11]` and `targetSum = 8`:
- The path `5 → 3` adds up to 8.
- The path `-3 → 11` also adds up to 8.
- The function returns `2`.

## Complexity
**Time: O(n²)** — In the worst case, each node checks all nodes below it.
**Space: O(h)** — The recursion stack depends on tree height `h`, reaching O(n) for a skewed tree.

## Edge Cases
- Empty tree: Returns `0`.
- Negative values: The recursion continues even when `remaining` becomes negative.
- Single node: Returns `1` if its value equals `targetSum`, otherwise `0`.
``` ``