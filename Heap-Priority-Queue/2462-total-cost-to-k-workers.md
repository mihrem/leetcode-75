# 2462. Total Cost to Hire K Workers
**Difficulty:** Hard | **Language:** Python 3

## Approach
I used two min-heaps to hire workers with the lowest costs.
- Initialize `left` and `right` at both ends of `costs`.
- Add up to `candidates` workers to each heap without overlap.
- Store each worker as `(cost, index)` to break ties using the smaller index.
- Compare the cheapest workers at the top of both heaps.
- Hire the cheaper worker and add their cost to `total`.
- Refill the heap from its corresponding side if workers remain.
- Repeat `k` times and return `total`.

## Example
For `costs = [5, 1, 3, 4, 2]`, `k = 3`, and `candidates = 2`:
- Hire worker with cost `1`, then add cost `3` to the left heap.
- Hire worker with cost `2`, then add cost `4` to the right heap.
- Hire worker with cost `3`.
- Total cost is `1 + 2 + 3 = 6`.

## Complexity
**Time O((c + k) log(c + 1))** — Building the heaps takes O(c log(c + 1)), and each hiring round takes O(log(c + 1)), where `c = candidates`.  
**Space O(min(n, c))** — The heaps store up to `2 * candidates` workers, where `n = len(costs)`.

## Edge Cases
- Equal costs: The worker with the smaller index is hired first.
- One heap is empty: Hire from the other heap.
- No workers remain outside the heaps: Continue hiring without refilling.