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
        hashTable = {None: None}

        cur = head
        while cur:
            hashTable[cur] = Node(cur.val)
            cur = cur.next
        
        cur = head
        while cur:
            hashTable[cur].next = hashTable[cur.next]
            hashTable[cur].random = hashTable[cur.random]
            cur = cur.next
        
        return hashTable[head]
            
        