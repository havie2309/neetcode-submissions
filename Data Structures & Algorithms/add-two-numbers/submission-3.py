# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
      current = l1
      count = 0
      num1 = 0
      while current is not None:
        num1 = num1 + current.val * 10 ** count
        count += 1
        current = current.next

      current = l2
      count = 0
      num2 = 0
      while current is not None:
        num2 = num2 + current.val * 10 ** count
        count += 1
        current = current.next

      num = num1 + num2
      dummy = ListNode(0)
      tail = dummy
      if num == 0:
        return ListNode(0)

      while num > 0:
        newNode = ListNode(num % 10)
        tail.next = newNode
        tail = newNode
        num //= 10

      return dummy.next
