# 1318. Minimum Flips to Make a OR b Equal to c
**Difficulty:** Medium | **Language:** Python 3
## Approach
I used bit manipulation to compare the bits of `a`, `b`, and `c`.
- Initialize `count` to 0 and find the largest bit length.
- Use `& 1` to extract the last bit of each number.
- Use `a1 | b1` to calculate the OR of the two bits.
- Use `add ^ c1` to check if the result differs from the target bit.
- If `c1` is 1 and the bits differ, one flip is needed.
- If `c1` is 0 and the bits differ, flip every `1` in `a1` and `b1`.
- Use `>>= 1` to move to the next bit.
- Return the total number of flips.
## Example
For `a = 2`, `b = 6`, and `c = 5`, three bit flips are needed.
## Complexity
**Time: O(n)** — The loop checks each bit position, where `n` is the largest bit length.
**Space: O(1)** — Only a fixed number of variables are used.