# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        result = []
        heapq.heapify(heap)
        for i in range(len(lists)):
            if lists[i] is not None:
                heapq.heappush(heap,(lists[i].val, i, lists[i]))
        while heap:
            val, i, node = heapq.heappop(heap)
            result.append(val)
            node = node.next
            if node is not None:
                heapq.heappush(heap,(node.val, i, node))
        head = ListNode(0)
        curr = head
        for i in result:
            curr.next = ListNode(i)
            curr = curr.next
        return head.next