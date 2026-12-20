# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        carry = 0
        ans = ListNode(0)
        head = ans

        while l1 and l2:
            v2 = l1.val + l2.val + carry
            if v2 >= 10:
                v2 %= 10
                carry = 1
            else:
                carry = 0
            ans.next = ListNode(v2)
            ans = ans.next
            l1 = l1.next
            l2 = l2.next

        if l1:
            while l1:
                v1 = l1.val + carry
                if v1 >= 10:
                    v1 %= 10
                    carry = 1
                else:
                    carry = 0
                ans.next = ListNode(v1)
                ans = ans.next
                l1 = l1.next
        else:
            while l2:
                v2 = l2.val + carry
                if v2 >= 10:
                    v2 %= 10
                    carry = 1
                else:
                    carry = 0
                ans.next = ListNode(v2)
                ans = ans.next
                l2 = l2.next

        if carry:
            ans.next = ListNode(1)

        return(head.next)
