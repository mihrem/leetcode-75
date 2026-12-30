# 735. Asteroid Collision
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used a stack to keep track of surviving asteroids.
- Loop through each asteroid in `asteroids`.
- A collision happens when the stack's top is positive and `i` is negative.
- If the stack's top is smaller than `abs(i)`, remove it using `pop()`.
- If both sizes are equal, remove the top and use `break` to discard `i`.
- If the stack's top is larger, use `break` to discard `i`.
- The `while` loop's `else` adds `i` if the loop finishes without a `break`.
- Return the stack containing the surviving asteroids.

## Code
```python
class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
        for i in asteroids:
            while stack and stack[-1] > 0 and i < 0:
                if stack[-1] < abs(i):
                    stack.pop()
                elif stack[-1] == abs(i):
                    stack.pop()
                    break
                else:
                    break
            else:
                stack.append(i)
        return stack
```
## Example
For `[5, 10, -5]`, `-5` collides with `10` and is destroyed.
The result is `[5, 10]`.

## Complexity
**Time: O(n)** — Each asteroid is added and removed at most once.  
**Space: O(n)** — The stack can store up to `n` asteroids.