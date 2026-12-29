# 2390. Removing Stars From a String
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used a stack (list) to remove stars and the characters before them.
- Initialize an empty list called `output`.
- Loop through each character in `s`.
- If the character is `"*"`, use `pop()` to remove the last character.
- Otherwise, add the character using `append()`.
- Use `"".join(output)` to return the final string.

## Code
```python
class Solution:
    def removeStars(self, s: str) -> str:
        output = []
        for char in s:
            if char == "*":
                output.pop()
            else:
                output.append(char)
        return "".join(output)
```
## Example
For `s = "leet**cod*e"`, removing each star and its preceding character gives `"lecoe"`.

## Complexity
**Time: O(n)** — Each character is processed once, and joining takes O(n).  
**Space: O(n)** — The stack can store up to `n` characters.