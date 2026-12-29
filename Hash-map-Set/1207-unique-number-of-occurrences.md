# 1207. Unique Number of Occurrences
**Difficulty:** Easy | **Language:** Python 3
## Approach
- Convert `arr` into a set to get unique numbers.
- Use `arr.count(num)` to count each number's occurrences.
- Compare the length of `occurrences` with its set length.
- Return `True` if all occurrence counts are unique.
## Code
```python
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        arr_set = set(arr)
        occurrences = []
        for num in arr_set:
            occurrences.append(arr.count(num))
        return len(occurrences) == len(set(occurrences))
```
## Complexity
**Time: O(n²)** — `count()` scans the list for each unique number.
**Space: O(n)** — Sets and the occurrences list store extra values.
## Example
`[1, 2, 2, 1, 1, 3]` has unique counts `3, 2, 1`, so return `True`.