"""
# Definition for a Node.
class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution(object):
    def copyRandomList(self, head):
        """
        :type head: Node
        :rtype: Node
        """
        if head == None:
            return None
        copy = Node(head.val)
        curr = copy
        listNode = [head]
        copyNode = [copy]
        while head.next != None:
            temp = Node(head.next.val)
            curr.next = temp
            curr = curr.next
            head = head.next
            listNode.append(head)
            copyNode.append(curr)
        for i in range(0,len(listNode)):
            if listNode[i].random != None:
                for j in range(0,len(listNode)):
                    if listNode[i].random == listNode[j]:
                        copyNode[i].random = copyNode[j]
        return copy