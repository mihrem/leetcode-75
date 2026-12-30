# 394. Decode String
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used a stack to decode the encoded string.
- Loop through each character and push it onto the stack.
- When `]` appears, pop characters until `[` is reached.
- Build `string` in its original order and remove `[`.
- Pop the digits to build the repeat count `num`.
- Repeat the string using `int(num) * string` and push it back.
- Join the remaining stack elements into the final string.

## Code
```python
class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for char in s:
            if char != "]":
                stack.append(char)
            else:
                string = ""
                while stack and stack[-1] != "[":
                    string = stack.pop() + string
                stack.pop()
                num = ""
                while stack and stack[-1].isdigit():
                    num = stack.pop() + num
                stack.append(int(num) * string)
        return "".join(stack)
```
## Example
`s = "3[a2[c]]"`  
First, `2[c]` becomes `"cc"`.  
Then, `3[acc]` becomes `"accaccacc"`.

## Complexity
**Time** depends on the decoded length and repeated string copying during concatenation.  
**Space: O(n + m)** — The stack and temporary strings store encoded and decoded content, where `n` is the input length and `m` is the decoded length.
```