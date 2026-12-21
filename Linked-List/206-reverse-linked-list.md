# 206. Reverse Linked List

**Difficulty:** Easy  
**Language:** Python 3

## Approach
I used an iterative approach with three pointers: `previous`, `current`, and `next_node`.

- Initialize `previous` as `None` and `current` as the head.
- Traverse the linked list using a while loop.
- Save the next node before changing the current node's pointer.
- Reverse the link by pointing `current.next` to `previous`.
- Move both pointers forward.
- Return `previous` as the new head.

## Code
```python
class Solution:
    def reverseList(self, head):
        if head is None:
            return head

        previous = None
        current = head

        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        return previous
```

## Complexity Analysis

- **Time Complexity: O(n)**  
  Each node is visited exactly once, so the number of operations grows linearly with the number of nodes.

- **Space Complexity: O(1)**  
  Only three additional pointers are used, regardless of the linked list size.

## Edge Cases
- Empty linked list: Returns `None`.
- Single node: Returns the same node.
- Multiple nodes: Reverses all links correctly.