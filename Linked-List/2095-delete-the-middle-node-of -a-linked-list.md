# 2095. Delete the Middle Node of a Linked List

**Difficulty:** Medium  
**Language:** Python 3

## Approach

I first count the nodes, then use the count to find and remove the middle node.

- If there is only one node, return `None` because deleting it leaves an empty list.
- Count the nodes by moving `current` through the list.
- Reset `current` to the head.
- Move through the list until it is just before the middle node.
- Skip the middle node by linking around it.
- Return `head`.

For an even number of nodes, the middle is the second of the two central nodes.

## Code

```python
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        count = 0
        current = head

        if head.next is None:
            return None

        while current:
            count += 1
            current = current.next

        current = head
        for i in range(count):
            if i == (count // 2) - 1:
                current.next = current.next.next
                break
            current = current.next

        return head
```

## Complexity Analysis

- **Time Complexity: O(n)**  
  The code traverses the list once to count the nodes, then traverses it again to reach the middle.

- **Space Complexity: O(1)**  
  It uses only a few variables, regardless of the list size.

## Edge Cases

- Single node: Returns `None`.
- Two nodes: Deletes the second node.
- Empty list: This code would raise an error at `head.next`; it assumes `head` is not `None`.