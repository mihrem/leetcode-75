# 2130. Maximum Twin Sum of a Linked List

**Difficulty:** Medium  
**Language:** Python 3

## Approach

I store the first and second halves of the list in separate arrays, then pair nodes from opposite ends.

- Count the nodes in the list.
- Save the first half’s values in `first_half`.
- Save the second half’s values in `last_half`.
- Reverse `last_half` so its values line up with their twin nodes.
- Add each pair and return the largest sum.

For example, with `5 → 4 → 2 → 1`, the twin sums are `5 + 1` and `4 + 2`. The maximum is `6`.

## Code

```python
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        current = head
        pair_sum = []
        first_half = []
        last_half = []
        count = 0

        while current:
            count += 1
            current = current.next

        current = head
        for i in range(count // 2):
            first_half.append(current.val)
            current = current.next

        for j in range(count // 2, count):
            last_half.append(current.val)
            current = current.next

        last_new = last_half[::-1]

        for i in range(count // 2):
            pair_sum.append(first_half[i] + last_new[i])

        return max(pair_sum)
```

## Complexity Analysis

- **Time Complexity: O(n)**  
  The code traverses the list to count its nodes and then visits each node to store its value. Reversing and pairing the arrays also take linear time.

- **Space Complexity: O(n)**  
  The arrays store values from the list, so their total size grows with the number of nodes.

## Edge Cases

- The solution assumes the list has an even number of nodes and at least two nodes, as guaranteed by the problem.
- With two nodes, there is one twin pair, and its sum is returned.