# 2542. Maximum Subsequence Score
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used sorting and a min-heap to find the maximum subsequence score.
- Pair each `nums2` value with its corresponding `nums1` value.
- Sort the pairs in descending order by `nums2`.
- Add each `nums1` value to the heap and update `total`.
- If the heap size exceeds `k`, remove the smallest value from `total`.
- When the heap contains `k` elements, calculate `score = total * b`.
- Update `best` if the score is larger.
- Return `best` after checking all pairs.

## Example
For `nums1 = [4, 2, 3]`, `nums2 = [2, 3, 1]`, and `k = 2`:
- Sorted pairs are `[(3, 2), (2, 4), (1, 3)]`.
- Select values `2` and `4` from `nums1`.
- Calculate the score: `(2 + 4) * 2 = 12`.
- The final maximum score is `12`.

## Complexity
**Time O(n log n)** — Sorting takes O(n log n), and heap operations take O(log k) each.  
**Space O(n)** — The pairs list stores `n` elements, and the heap stores up to `k + 1` elements.

## Edge Cases
- `k = 1`: Find the largest product of corresponding values.
- `k = len(nums1)`: Use every element.
- Duplicate values: The heap handles duplicates correctly.