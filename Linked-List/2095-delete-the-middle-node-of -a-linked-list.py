# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        count=0
        current=head
        if head.next is None:
            return None

        while current:
            count+=1
            current=current.next
        current=head
        for i in range(count):
            if i==(count//2)-1:
                current.next=current.next.next
                break
            current=current.next

        return head
        
    