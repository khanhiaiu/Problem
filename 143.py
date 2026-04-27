class Solution(object):
    def reorderList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: None Do not return anything, modify head in-place instead.
        """
        node = []
        curr = head
        while curr != None:
            node.append(curr)
            curr = curr.next
        r,l = 0, len(node) - 1
        while r < l:
            node[r].next = node[l]
            node[l].next = node[r+1]
            node[r+1].next = None
            r+=1
            l-=1