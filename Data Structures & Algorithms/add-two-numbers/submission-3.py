# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        temp1=l1
        temp2=l2
        head=None
        while temp1 and temp2:
            temp1=temp1.next
            temp2=temp2.next
        if not temp1:
            head=l2
        else:
            head=l1
        headnew=head
        if not head:
            return head
        carry=0
        while l1 or l2:
            total = (l1.val if l1 else 0) + (l2.val if l2 else 0) + carry
            if total < 10:
                head.val = total
                carry=0
            else:
                head.val = total % 10
                carry = total // 10    
            l1=l1.next if l1 else None
            l2=l2.next if l2 else None
            head=head.next

        if carry:
            temphead=headnew
            while temphead.next:
                temphead=temphead.next
            temphead.next=ListNode(carry,None)
        
        return headnew
            
