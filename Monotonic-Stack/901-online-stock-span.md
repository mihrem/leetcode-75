# 901. Online Stock Span
**Difficulty:** Medium | **Language:** Python 3

## Approach
I used a monotonic stack to calculate the stock span.
- Store each price and its span in `self.stack`.
- Start `span` at 1 for the current day.
- Pop previous prices that are smaller than or equal to `price`.
- Add their stored spans to the current span.
- Push `[price, span]` onto the stack and return `span`.

## Code
```python
class StockSpanner:
    def __init__(self):
        self.stack = []
    def next(self, price: int) -> int:
        span = 1
        while self.stack and self.stack[-1][0] <= price:
            previous = self.stack.pop()
            span += previous[1]
        self.stack.append([price, span])
        return span
```
## Example
For prices `[100, 80, 60, 70, 60, 75, 85]`, the spans are `[1, 1, 1, 2, 1, 4, 6]`.

## Complexity
**Time: O(1) amortized** — Each price is pushed and popped at most once. A single call can take O(n).
**Space: O(n)** — The stack can store up to `n` prices.
```