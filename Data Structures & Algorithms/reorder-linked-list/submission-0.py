# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        count = 0
        node = head
        while node:
            count += 1
            node = node.next

        half = (count + 1) // 2
        node = head
        for i in range(half):
            node = node.next
        second = node

        node = head
        for i in range(half-1):
            node = node.next
        node.next = None


        cur = None
        prev = None
        while second:
            prev = cur
            cur = second
            second = second.next
            cur.next = prev

        second = cur

        first = head

        while second:
            temp1 = first.next
            temp2 = second.next

            first.next = second
            second.next = temp1

            first = temp1
            second = temp2


        