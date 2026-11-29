# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
      carry = 0
      current1 = l1
      current2 = l2
      dummy = ListNode(0)
      tail = dummy 

      while current1 is not None or current2 is not None or carry:
        if current1 is not None:
            digit1 = current1.val
        else:
            digit1 = 0
        if current2 is not None:
            digit2 = current2.val
        else: 
            digit2 = 0

        total = digit1 + digit2 + carry
        digit = total % 10
        carry = total // 10

        newNode = ListNode(digit)
        tail.next = newNode
        tail = newNode
        if current1 is not None:
            current1 = current1.next 
        if current2 is not None:
            current2 = current2.next 

      return dummy.next

