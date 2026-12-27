# 392. Is Subsequence
**Difficulty:** Easy  
**Language:** Python 3

## Approach
I used two pointers to check if `s` is a subsequence of `t`.
- Start both pointers at index 0.
- If `s[left] == t[right]`, increase `left`.
- Always increase `right` to check the next character in `t`.
- Return `True` if all characters in `s` have been matched.

## Code
```python
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        left = 0
        right = 0
        while right < len(t) and left < len(s):
            if s[left] == t[right]:
                left += 1
            right += 1
        return left == len(s)
```
## Example
`s = "abc"`, `t = "ahbgdc"`  
Match `a`, skip `h`, match `b`, skip `g` and `d`, then match `c`.  
`left` reaches 3, so the function returns `True`.

## Complexity Analysis
- **Time: O(n)** — In the worst case, we check every character in `t` once, where `n = len(t)`.
- **Space: O(1)** — Only two pointers are needed.

## Edge Cases
- Empty `s`: Returns `True`.
- Empty `t` with non-empty `s`: Returns `False`.
- Characters in the wrong order: Returns `False`.