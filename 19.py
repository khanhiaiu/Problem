# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        if head.next == None:
            return None
        curr = head
        node = []
        while curr != None:
            node.append(curr)
            curr = curr.next
        if len(node)-n-1 >= 0:
            node[len(node)-1-n].next = node[len(node)-n-1].next.next
        else: head = node[1]
        return head