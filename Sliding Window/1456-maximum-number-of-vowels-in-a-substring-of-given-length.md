# 1456. Maximum Number of Vowels in a Substring of Given Length
**Difficulty:** Medium  
**Language:** Python 3

## Approach
I used the sliding window technique to count vowels in a window of length `k`.
- Count vowels in the first `k` characters.
- Slide the window by subtracting the outgoing vowel, if any.
- Add the incoming vowel, if any, and update `maximum`.

## Code
```python
class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = ['a', 'e', 'i', 'o', 'u']
        word = s[:k]
        num_vowel = 0
        for letter in word:
            if letter in vowels:
                num_vowel += 1
        maximum = num_vowel
        for i in range(k, len(s)):
            if s[i-k] in vowels:
                num_vowel -= 1
            if s[i] in vowels:
                num_vowel += 1
            maximum = max(num_vowel, maximum)
        return maximum
```
## Example
`s = "abciiidef"`, `k = 3`  
The first window `"abc"` has 1 vowel. The window `"iii"` has 3 vowels, so the result is `3`.
## Complexity Analysis
- **Time: O(n)** — The first loop checks `k` characters, and the second checks the remaining `n-k` positions.
- **Space: O(k)** — The substring `word` stores `k` characters.
## Edge Cases
- `k = 1`: Returns 1 if a vowel exists, otherwise 0.
- No vowels: Returns 0.
- All vowels: Returns `k`.