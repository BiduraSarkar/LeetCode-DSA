# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
       
        if head == None:
            return head
        temp = head
        n=0
        while temp:
            temp = temp.next
            n+=1

        curr = head
        prev = None
        flag = 0
        temp2 = None
        while k <= n:
            i= 1
            while i<=k:
                if i == 1:
                    temp2 = temp
                    temp = curr
                nn = curr.next
                curr.next = prev
                prev = curr
                curr = nn           
                i += 1
            if flag == 0:
                head = prev
                flag = 1
            else:
                temp2.next = prev
            n = n - k
            prev = None

        temp.next = curr
        
        return head      