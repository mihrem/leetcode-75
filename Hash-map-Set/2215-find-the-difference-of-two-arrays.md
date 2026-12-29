# 2215. Find the Difference of Two Arrays
**Difficulty:** Easy  
**Language:** Python 3
## Approach
I used sets to find unique elements in each array.
- Convert both lists into sets to remove duplicates.
- Use `set1 - set2` and `set2 - set1` to find different elements.
- Convert both differences into lists and return them.
## Code
```python
class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        set1 = set(nums1)
        set2 = set(nums2)
        set1_difference1 = set1 - set2
        set2_difference2 = set2 - set1
        answer = [list(set1_difference1), list(set2_difference2)]
        return answer
```
## Complexity
**Time: O(n + m)** — Both arrays are processed using sets.  
**Space: O(n + m)** — Extra space stores the sets and results.
## Example
`nums1 = [1, 2, 3]`, `nums2 = [2, 4, 6]` → `[[1, 3], [4, 6]]`