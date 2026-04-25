# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        # list size 1 or 0, do nothing 
        if not head or not head.next:
            return head
        

        curr = head
        prev = None 
        
        while curr.next:
            # save the next node 
            next_node = curr.next

            # reverse the linkage 
            curr.next = prev

            # save the new previous 
            prev = curr

            # iterate through the list 
            # 
            curr = next_node
        
        curr.next = prev 
        return curr 


