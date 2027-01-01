# 2336. Smallest Number in Infinite Set
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used a min-heap and a set to manage the infinite set efficiently.
- Initialize `next_num` to 1, `heap` as an empty list, and `present` as an empty set.
- `popSmallest()` checks whether the heap contains added-back numbers.
- If the heap is not empty, remove its smallest number and remove it from `present`.
- Otherwise, return `next_num` and increase it by 1.
- `addBack()` checks if the number was previously removed and is not already in the set.
- Use `heappush()` to add the number back to the heap.
- Add it to `present` to prevent duplicates.

## Example
- Initially, the infinite set contains `[1, 2, 3, 4, ...]`.
- `popSmallest()` returns `1`.
- `popSmallest()` returns `2`.
- `addBack(1)` adds `1` back to the heap.
- `popSmallest()` returns `1` again.

## Complexity
**Time O(log m)** — Heap insertion and removal take logarithmic time, where `m` is the number of added-back numbers.  
**Space O(m)** — The heap and set store the numbers added back.

## Edge Cases
- Empty heap: Return `next_num`.
- Duplicate `addBack()` calls: The set prevents duplicates.
- Number not yet removed: Ignore the `addBack()` request.
```