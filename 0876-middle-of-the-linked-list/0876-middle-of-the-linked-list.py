# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        count = 0 
        curr = head 
        while curr:
            count += 1
            curr = curr.next 
        print(count)

        num = count//2
        curr = head 
        
        steps = 0
        while steps<num:
            curr = curr.next 
            steps += 1 
        return curr
        

        