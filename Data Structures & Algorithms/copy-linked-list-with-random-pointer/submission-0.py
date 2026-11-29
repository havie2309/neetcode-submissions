"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        current = head 
        copy = {}
        while current is not None:
            copy[current] = Node(current.val)
            current = current.next

        current = head
        while current is not None:
            newNode = copy[current]
            newNode.next = copy.get(current.next)
            newNode.random = copy.get(current.random)
            current = current.next

        return copy.get(head)

        