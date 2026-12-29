# 1657. Determine if Two Strings Are Close
**Difficulty:** Medium | **Language:** Python 3
## Approach
I used dictionaries to count character frequencies in both words.
- Check if both words have equal lengths and contain the same characters.
- Count each character using `count1` and `count2`.
- Compare sorted frequencies to determine if the words are close.
## Code
```python
class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        count1 = {}
        count2 = {}
        if len(word1) != len(word2):
            return False
        if set(word1) != set(word2):
            return False
        for char in word1:
            if char in count1:
                count1[char] += 1
            else:
                count1[char] = 1
        for char in word2:
            if char in count2:
                count2[char] += 1
            else:
                count2[char] = 1
        return sorted(count1.values()) == sorted(count2.values())
```
## Example
`"cabbba"` and `"abbccc"` have the same characters and sorted frequencies `[1, 2, 3]`, so return `True`.
## Complexity
**Time: O(n)** — Counting scans both words; sorting at most 26 frequencies takes constant time.
**Space: O(1)** — Dictionaries and sets store at most 26 lowercase English letters.