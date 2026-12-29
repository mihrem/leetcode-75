# 649. Dota2 Senate
**Difficulty:** Medium | **Language:** Python 3
## Approach
I used two deques to simulate the voting process.
- Store Radiant and Dire senator indices in separate deques.
- Remove the first index from each deque using `popleft()`.
- Compare `r_voting` and `d_voting` to see who votes first.
- Add the winning senator's index plus `length` back to their deque for the next round.
- Repeat until one deque is empty.
- Return the party that still has senators.
## Example
For `senate = "RDD"`, the deques start as `R = [0]` and `D = [1, 2]`.
- Radiant at index `0` bans Dire at index `1` and returns with index `3`.
- Dire at index `2` bans Radiant at index `3`.
- The function returns `"Dire"`.
## Complexity
**Time: O(n)** — Each voting round eliminates one senator, and deque operations take O(1) time.
**Space: O(n)** — The two deques store up to `n` senator indices.