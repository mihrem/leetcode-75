# 215. Kth Largest Element in an Array
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used a min-heap to find the kth largest element.
- Create an empty list called `heap`.
- Loop through each number in `nums`.
- Use `heapq.heappush()` to add the number to the heap.
- If the heap size exceeds `k`, remove the smallest number using `heapq.heappop()`.
- The heap keeps the `k` largest numbers.
- Return `heap[0]`, which is the kth largest element.

## Example
For `nums = [3, 2, 1, 5, 6, 4]` and `k = 2`:
- Add each number and remove the smallest whenever the heap exceeds size 2.
- The final heap contains `[5, 6]`.
- Return `5` because it is the second largest number.

## Complexity
**Time O(n log k)** — Each heap insertion or removal takes O(log k) time for `k > 1`. When `k = 1`, the total time is O(n).  
**Space O(k)** — The heap stores at most `k + 1` elements temporarily.

## Edge Cases
- `k = 1` returns the largest number.
- `k = len(nums)` returns the smallest number.
- Duplicate numbers are counted separately.