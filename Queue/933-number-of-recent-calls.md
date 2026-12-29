# 933. Number of Recent Calls
**Difficulty:** Easy | **Language:** Python 3

## Approach
I used a deque to store recent request times.
- Initialize an empty deque called `self.q`.
- Add each new time `t` using `append()`.
- Remove times older than `t - 3000` using `popleft()`.
- Return the number of remaining requests using `len(self.q)`.

## Code
```python
from collections import deque

class RecentCounter:
    def __init__(self):
        self.q = deque()

    def ping(self, t: int) -> int:
        self.q.append(t)
        while self.q and self.q[0] < t - 3000:
            self.q.popleft()
        return len(self.q)
```
## Example
`ping(1), ping(100), ping(3001), ping(3002)` → `1, 2, 3, 3`  
At `3002`, time `1` is removed because it is outside the 3000 ms window.

## Complexity
- **Time: O(1) amortized** — Each request is added and removed at most once.
- **Space: O(w)** — The deque stores `w` requests within the recent time window.