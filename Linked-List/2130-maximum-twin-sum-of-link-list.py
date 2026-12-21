# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        current=head
        pair_sum=[]
        first_half=[]
        last_half=[]
        count=0
        while current:
            count+=1
            current=current.next
        current=head
        for i in range(count//2):
            first_half.append(current.val)
            current=current.next 
        for j in range(count//2,count):
            last_half.append(current.val)
            current=current.next
        last_new=last_half[::-1]
        for i in range(count//2):
            pair_sum.append(first_half[i]+last_new[i])
        return max(pair_sum)